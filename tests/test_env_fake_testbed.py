"""End-to-end test of handover/env.py against BrokerCore over real ZMQ, with
a fake testbed thread in place of srsENB/srsUE (no sudo, no srsRAN)."""
import json
import threading
import time
import unittest

import zmq

from handover.broker_core import BrokerCore
from handover.config import SAMPLE_RATE_HZ
from handover.env import RLHandoverEnv

PORT = 15556
SAMPLES_PER_MS = round(SAMPLE_RATE_HZ / 1000)


class FakeTestbed:
    """Pushes IQ sample counts ~20x faster than real time and writes srsENB-like
    log lines: (re)attach on cell 0, handover to cell 1 when cell 1 is 3 dB
    stronger, and back to cell 0 if the UE is reset while on cell 1."""

    def __init__(self, core):
        self.core = core
        self.stop = False
        self.ue_cell = 1          # pretend the previous episode ended on cell 1

    def log(self, cell, text):
        ts = time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime()) + ".%06d" % (time.time() % 1 * 1e6)
        self.core.on_log_line(f"{ts} [RRC    ] [I] {text}", cell)

    def run(self):
        while not self.stop:
            self.core.on_samples(SAMPLES_PER_MS * 20)   # 20 ms of radio time
            link = self.core.link
            if not self.core.moving and self.ue_cell != 0 and self.core.distance == 0.0:
                self.log(1, "Removed user rnti=0x46")
                self.log(0, "Rx SRB1 PDU, rnti=0x47 - rrcConnectionSetupComplete (20 B)")
                self.ue_cell = 0
            elif self.core.moving and self.ue_cell == 0 and link.rsrp_dbm[1] - link.rsrp_dbm[0] > 3:
                self.log(1, "User rnti=0x47 successfully handovered to cell_id=0x2")
                self.log(0, "Removed user rnti=0x47")
                self.ue_cell = 1
            time.sleep(0.001)


def serve(core, ctx, stop):
    sock = ctx.socket(zmq.REP)
    sock.setsockopt(zmq.RCVTIMEO, 200)
    sock.bind(f"tcp://127.0.0.1:{PORT}")
    while not stop.is_set():
        try:
            msg = sock.recv_json()
        except zmq.error.Again:
            continue
        sock.send_string(json.dumps(core.handle(msg)))
    sock.close(linger=0)


class TestEnvAgainstFakeTestbed(unittest.TestCase):
    def test_episode(self):
        core = BrokerCore()
        ctx = zmq.Context()
        stop = threading.Event()
        threading.Thread(target=serve, args=(core, ctx, stop), daemon=True).start()
        bed = FakeTestbed(core)
        threading.Thread(target=bed.run, daemon=True).start()
        env = RLHandoverEnv(broker_addr=f"tcp://127.0.0.1:{PORT}", connect_timeout_s=10, step_timeout_s=10)
        try:
            for seed in (1, 2):
                obs, info = env.reset(seed=seed, options={"speed": 30.0})
                self.assertEqual(obs.shape, (10,))
                hos, done, steps = 0, False, 0
                while not done:
                    obs, r, term, trunc, info = env.step((3, 8))
                    hos += info["handovers"]
                    done = term or trunc
                    steps += 1
                # 500 m at 30 m/s = 16.7 s of radio time = 34 steps of 0.5 s
                self.assertTrue(33 <= steps <= 35, steps)
                self.assertTrue(info["route_end"])
                self.assertGreaterEqual(hos, 1)
                self.assertEqual(info["serving_cell"], 1)
                self.assertFalse(info["stack_rlf"])
        finally:
            bed.stop = True
            env.close()
            stop.set()
            time.sleep(0.3)
            ctx.term()


if __name__ == "__main__":
    unittest.main()
