"""Gymnasium environment on the live srsRAN testbed.

Action  -> UDP "<2*A3_dB>,<TTT enum>" to both patched srsENBs (only when it
           changes; every change is an RRC reconfiguration that restarts the
           UE's TTT timer).
State   <- the broker (handover/broker.py) over ZMQ REQ/REP on port 5556.

One step = STEP_S of *radio* time measured by the broker's sample clock, not
wall-clock time. Serving cell, handovers, ping-pongs and RLF are tracked by the
broker from srsENB log events; reward and observation come from the modules
shared with the surrogate, so both environments score policies identically.
"""
import json
import socket
import time

import gymnasium as gym
import zmq
from gymnasium import spaces

from .config import N_A3, N_TTT, STEP_S, TTT_MS, UE_SETTLE_S, ScenarioConfig
from .mobility import StepSummary, compute_reward
from .observation import ObservationBuilder, observation_space
from .steplog import StepLogger
from .surrogate import DEFAULT_ACTION

ENB_UDP_PORTS = (5566, 5567)   # 5555 + (enb_id & 0xF) for enb_id 0x19B / 0x19C


class _LinkView:
    def __init__(self, rsrp, sinr):
        self.rsrp_dbm, self.sinr_db = tuple(rsrp), tuple(sinr)


class RLHandoverEnv(gym.Env):
    metadata = {"render_modes": []}

    def __init__(self, cfg: ScenarioConfig = None, log_file=None, enb_ip="127.0.0.1",
                 broker_addr="tcp://127.0.0.1:5556", connect_timeout_s=120.0, step_timeout_s=30.0):
        super().__init__()
        self.cfg = cfg or ScenarioConfig()
        self.observation_space = observation_space()
        self.action_space = spaces.MultiDiscrete([N_A3, N_TTT])
        self.enb_ip = enb_ip
        self.broker_addr = broker_addr
        self.connect_timeout_s = connect_timeout_s
        self.step_timeout_s = step_timeout_s
        self.udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.zctx = zmq.Context()
        self._open_broker_socket()
        self.obs_builder = ObservationBuilder(self.cfg)
        self.logger = StepLogger(log_file) if log_file else None
        self.episode = 0
        self.last_status = {}

    # --- broker / eNB I/O --------------------------------------------------
    def _open_broker_socket(self):
        self.sock = self.zctx.socket(zmq.REQ)
        self.sock.setsockopt(zmq.RCVTIMEO, 5000)
        self.sock.setsockopt(zmq.LINGER, 0)
        self.sock.connect(self.broker_addr)

    def _call(self, **msg):
        for attempt in range(3):
            try:
                self.sock.send_json(msg)
                reply = json.loads(self.sock.recv_string())
                if "error" in reply:
                    raise RuntimeError(f"broker error: {reply['error']}")
                return reply
            except zmq.error.Again:
                print(f"[env] broker did not answer {msg.get('cmd')!r} (attempt {attempt + 1}); reconnecting")
                self.sock.close()
                self._open_broker_socket()
        raise RuntimeError("ZMQ broker unreachable on " + self.broker_addr)

    def _send_config(self, action):
        msg = f"{2 * action[0]},{action[1]}".encode()
        for port in ENB_UDP_PORTS:
            self.udp.sendto(msg, (self.enb_ip, port))

    def _wait(self, predicate, timeout_s, what):
        t0 = time.monotonic()
        while True:
            st = self._call(cmd="status")
            self.last_status = st
            if predicate(st):
                return st
            if time.monotonic() - t0 > timeout_s:
                raise TimeoutError(f"timed out after {timeout_s:.0f}s waiting for {what}; last status {st}")
            time.sleep(0.02)

    # --- gym API -----------------------------------------------------------
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.episode += 1
        self.step_count = 0
        if seed is None:
            seed = int(self.np_random.integers(2**31))
        speed = (options or {}).get("speed")
        # The eNBs keep the last configuration across episodes: restore the
        # rr*.conf default so every episode starts like the surrogate does.
        self._send_config(DEFAULT_ACTION)
        self.requested = DEFAULT_ACTION
        self._call(cmd="reset", seed=seed, speed=speed)
        # At distance 0 the UE must (re)connect to cell 0: after an episode that
        # ended on cell 1 it goes through RLF + re-establishment/attach, which
        # takes several seconds. Never start an episode on an unknown cell.
        self._wait(lambda s: s["serving_cell"] == 0, self.connect_timeout_s, "UE connected to cell 0")
        # Let srsUE age out the previous episode's cells (see UE_SETTLE_S).
        t_conn = self.last_status["radio_time"]
        self._wait(lambda s: s["serving_cell"] == 0 and s["radio_time"] >= t_conn + UE_SETTLE_S,
                   self.connect_timeout_s, "stale neighbour measurements to expire")
        st = self._call(cmd="start")
        self.radio_t = st["radio_time"]
        self.obs_builder.reset()
        obs, _ = self._observe()
        return obs, {"speed": self._last["speed"]}

    def step(self, action):
        self.step_count += 1
        action = (int(action[0]), int(action[1]))
        reconfigured = action != self.requested
        if reconfigured:
            self._send_config(action)
            self.requested = action

        target = self.radio_t + STEP_S
        self._wait(lambda s: s["radio_time"] >= target, self.step_timeout_s, "radio clock")
        self.radio_t = target
        obs, summary = self._observe(reconfigured)
        reward = compute_reward(summary, self.cfg.reward)
        terminated = summary.rlf or summary.route_end
        truncated = not terminated and self.step_count >= self.cfg.max_steps
        info = summary.to_dict()
        info.update(distance=self._last["distance"], speed=self._last["speed"],
                    radio_time=self._last["radio_time"], stack_rlf=self._last["stack_rlf"],
                    success=summary.route_end and not summary.rlf,
                    radio_rate=self.last_status.get("radio_rate"))
        if self.logger:
            self.logger.log(self.episode, self.step_count, self._last["radio_time"], self._last["distance"],
                            self._last["speed"], _LinkView(self._last["rsrp"], self._last["sinr"]),
                            summary, action, reward)
        return obs, reward, terminated, truncated, info

    def _observe(self, reconfigured=False):
        o = self._call(cmd="observe")
        self._last = o
        s = o["summary"]
        s["reconfigured"] = reconfigured
        summary = StepSummary(**s)
        serving = o["serving_cell"] if o["serving_cell"] is not None else summary.serving_cell
        obs = self.obs_builder.build(o["rsrp"], o["sinr"], serving, o["speed"], o["distance"],
                                     self.requested, o["time_since_ho"])
        return obs, summary

    def close(self):
        self.udp.close()
        self.sock.close()
        self.zctx.term()
        if self.logger:
            self.logger.close()


def action_to_str(action):
    return f"A3={int(action[0])} dB, TTT={TTT_MS[int(action[1])]} ms"
