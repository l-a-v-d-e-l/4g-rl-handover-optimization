"""Transport-independent core of the ZMQ broker.

The IQ threads call `on_samples()`, the log tail threads call `on_log_line()`
and the state server calls `handle()`. Keeping this free of ZMQ makes the
logic unit-testable (tests/test_broker_core.py).

Time base: everything runs on the *radio clock*, i.e. the number of IQ
samples that have actually flowed to the UE divided by the sample rate. srsRAN
over ZMQ is not tied to wall-clock time, so a wall-clock `sleep(0.5)` (the old
design) did not correspond to 500 ms of radio time.
"""
import csv
import threading
import time

import numpy as np

from .channel import Channel
from .config import SAMPLE_RATE_HZ, TICK_S, ScenarioConfig
from .mobility import MobilityTracker, RadioLinkMonitor
from .motion import Motion
from .srslog_events import REEST, ServingCellTracker, parse_line

# A context removal is followed by HO_IN / re-attach within a few hundred ms
# in normal operation; only a longer gap means the stack really lost the UE.
DISCONNECT_GRACE_S = 1.0
UE_SINR_CEILING_DB = None   # e.g. 30.0 to enable DL noise


class StreamAligner:
    """Aligns eNB1's DL samples to eNB0's block lengths.

    The two eNBs do not always return equally long blocks (e.g. 3 ms vs 1 ms
    at start-up). Truncating both to the shorter one silently dropped eNB0
    samples, shifting the UE's subframe timing so its PRACH was never
    detected. eNB0 is the timing reference (its block length is what the UE
    receives and what the radio clock counts); eNB1 is buffered.
    """

    def __init__(self):
        self._pending = np.zeros(0, np.complex64)

    def align(self, iq0, iq1):
        buf = np.concatenate((self._pending, iq1)) if len(self._pending) else iq1
        n = len(iq0)
        if len(buf) >= n:
            out, self._pending = buf[:n], buf[n:].copy()
        else:
            out = np.concatenate((buf, np.zeros(n - len(buf), np.complex64)))
            self._pending = np.zeros(0, np.complex64)
        return out


def mix_dl(iq0, iq1, g0, g1, noise_rel, rng):
    """UE downlink block: g0*eNB0 + g1*eNB1 + receiver noise, always complex64.

    noise_rel is the noise power relative to one cell's TX power; the TX power
    is estimated from the eNB0 block itself. All arithmetic is kept in float32
    on purpose: any float64 scalar would promote the block to complex128 and
    double its byte size, which desyncs srsRAN (H23).
    """
    n = min(len(iq0), len(iq1))
    out = iq0[:n] * np.float32(g0) + iq1[:n] * np.float32(g1)
    if noise_rel > 0.0 and n:
        p_tx = float(np.vdot(iq0[:n], iq0[:n]).real) / n
        sigma = np.float32(np.sqrt(p_tx * noise_rel / 2.0))
        out += (rng.standard_normal(2 * n, dtype=np.float32) * sigma).view(np.complex64)
    return out.astype(np.complex64, copy=False)


class BrokerCore:
    def __init__(self, cfg: ScenarioConfig = None, sample_rate=SAMPLE_RATE_HZ, event_log_path=None):
        self.cfg = cfg or ScenarioConfig()
        self.sample_rate = sample_rate
        self.lock = threading.Lock()
        self.channel = Channel(self.cfg.channel)
        self.motion = Motion(self.cfg.motion)
        self.route_m = self.channel.route.length
        self.cells = ServingCellTracker()
        self.tracker = MobilityTracker(self.cfg.reward)
        self.rlm = RadioLinkMonitor(self.cfg.rlm)

        self.radio_time = 0.0
        self._next_tick = 0.0
        self._pending_events = []
        self.moving = False
        self.distance = 0.0
        self.link = None
        self.gains = (1.0, 0.0)
        self.dl_noise_rel = 0.0   # DL noise power relative to one cell's TX power
        self.rlf = False
        self.stack_rlf = False
        self._disconnected_since = None
        self.start_radio_time = 0.0
        self._wall_ref = (time.monotonic(), 0.0)
        self.radio_rate = None   # radio seconds per wall second (diagnostic)

        self._event_csv = None
        if event_log_path:
            f = open(event_log_path, "w", newline="")   # one file per broker run
            self._event_csv = (f, csv.writer(f))

        rng = np.random.default_rng(0)
        self.motion.new_episode(rng)
        self.channel.new_episode(rng)
        self._update_link()

    # --- inputs ----------------------------------------------------------
    def on_samples(self, n_samples):
        """Called by the DL thread for every IQ block delivered to the UE."""
        with self.lock:
            self.radio_time += n_samples / self.sample_rate
            while self.radio_time >= self._next_tick:
                self._tick(self._next_tick)
                self._next_tick += TICK_S
            return self.gains

    def on_log_line(self, line, cell):
        ev = parse_line(line, cell)
        if ev is None:
            return
        with self.lock:
            self._pending_events.append(ev)
            self._log_event(ev)

    # --- physics tick ------------------------------------------------------
    def _tick(self, t):
        # Apply log events in srsRAN timestamp order (two tail threads race).
        if self._pending_events:
            # RLC_FAIL is only logged: the *source* eNB reports "Max RLC retx"
            # after every successful handover, so it is not an RLF signal.
            for ev in sorted(self._pending_events):
                if ev.kind == REEST and self.moving:
                    # Re-establishment = the real stack went through RLF or a
                    # failed handover (the surrogate also ends the episode then).
                    self.stack_rlf = True
                target = self.cells.apply(ev)
                if target is not None and self.moving:
                    self.tracker.handover(t, target, self.cfg.ue.ho_interruption_s)
                    self.rlm.on_handover()
            self._pending_events.clear()
        if self.cells.serving_cell is not None:
            self.tracker.serving_cell = self.cells.serving_cell

        if self.moving:
            self.distance = self.motion.advance(self.distance, TICK_S, self.route_m)
        self._update_link()
        if self.moving:
            cell = self.cells.serving_cell
            if cell is None:
                # UE lost its RRC connection in srsRAN itself (real RLF/release)
                if self._disconnected_since is None:
                    self._disconnected_since = t
                elif t - self._disconnected_since >= DISCONNECT_GRACE_S:
                    self.stack_rlf = True
            else:
                self._disconnected_since = None
                sinr = self.link.sinr_db[cell]
                self.tracker.sample(t, sinr)
                if self.rlm.update(t, sinr):
                    self.rlf = True

    def _update_link(self):
        self.link = self.channel.state(self.distance)
        # Plain Python floats: a numpy float64 gain would promote the complex64
        # IQ blocks to complex128 and double their byte size, which desyncs
        # srsRAN's ZMQ stream (the 2026-10-14 testbed stall).
        self.gains = tuple(min(1.0, float(self.channel.iq_gain(r))) for r in self.link.rsrp_dbm)
        # Optional UE receiver noise (ZMQ itself is noise-free): AWGN at
        # UE_SINR_CEILING_DB below the strongest cell. Off by default; it did
        # not change srsUE's behaviour in the tests and costs ~0.5 ms CPU/block.
        self.dl_noise_rel = (0.0 if UE_SINR_CEILING_DB is None
                             else max(self.gains) ** 2 * 10 ** (-UE_SINR_CEILING_DB / 10))

    # --- commands from the RL environment ---------------------------------
    def handle(self, msg):
        cmd = msg.get("cmd")
        with self.lock:
            if cmd == "status":
                return self._status()
            if cmd == "reset":
                return self._reset(msg.get("seed"), msg.get("speed"))
            if cmd == "start":
                self.moving = True
                self.start_radio_time = self.radio_time
                self.tracker.reset(self.cells.serving_cell or 0)
                self.rlm.reset()
                return self._status()
            if cmd == "observe":
                return self._observe()
        return {"error": f"unknown cmd {cmd!r}"}

    def _reset(self, seed, speed):
        self.moving = False
        self.distance = 0.0
        self.rlf = self.stack_rlf = False
        self._disconnected_since = None
        rng = np.random.default_rng(seed)
        self.motion.new_episode(rng, speed)   # before the channel: keeps the RNG order
        self.channel.new_episode(rng)
        self._update_link()
        return {"ok": True, "speed": self.motion.speed_mps}

    def _status(self):
        now = time.monotonic()
        w0, r0 = self._wall_ref
        if now - w0 >= 5.0:
            rate = (self.radio_time - r0) / (now - w0)
            self.radio_rate = rate if self.radio_rate is None else 0.7 * self.radio_rate + 0.3 * rate
            self._wall_ref = (now, self.radio_time)
        return {
            "radio_time": self.radio_time,
            "serving_cell": self.cells.serving_cell,
            "moving": self.moving,
            "distance": self.distance,
            "radio_rate": self.radio_rate,
        }

    def _observe(self):
        route_end = self.distance >= self.route_m
        summary = self.tracker.close_step(rlf=self.rlf or self.stack_rlf, route_end=route_end)
        serving = self.cells.serving_cell
        last_ho = self.tracker.last_ho_time
        return {
            "summary": summary.to_dict(),
            "stack_rlf": self.stack_rlf,
            "radio_time": self.radio_time,
            "distance": self.distance,
            "speed": self.motion.speed_mps,
            "serving_cell": serving,
            "rsrp": list(self.link.rsrp_dbm),
            "sinr": list(self.link.sinr_db),
            "time_since_ho": self.radio_time - (last_ho if last_ho is not None else self.start_radio_time),
        }

    def _log_event(self, ev):
        if self._event_csv:
            f, w = self._event_csv
            w.writerow([f"{self.radio_time:.4f}", f"{ev.log_time:.6f}", ev.cell, ev.kind, f"{self.distance:.2f}"])
            f.flush()
