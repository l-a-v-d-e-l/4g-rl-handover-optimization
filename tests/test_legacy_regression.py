"""The default scenario (2 cells, straight road, constant speed) is what the
live testbed runs and what Deney 10/11 measured. Generalising the code to N
cells and variable speed must not change it by a single bit: these
fingerprints were recorded on 2026-10-14 before that refactor."""
import json
import unittest
from pathlib import Path

from handover.broker_core import BrokerCore
from handover.config import SAMPLE_RATE_HZ
from handover.surrogate import SurrogateHandoverEnv

DATA = Path(__file__).parent
SAMPLES_PER_MS = round(SAMPLE_RATE_HZ / 1000)


class TestLegacyScenarioUnchanged(unittest.TestCase):
    def test_surrogate_fingerprint(self):
        fp = json.loads((DATA / "data_legacy_fingerprint.json").read_text())
        env = SurrogateHandoverEnv()
        for pol_str, rows in fp.items():
            pol = tuple(int(x) for x in pol_str.strip("()").split(","))
            for seed, expected in zip(range(10000, 10030), rows):
                obs, info = env.reset(seed=seed)
                first = [round(x, 6) for x in obs.tolist()]
                tot, done, steps, hos = 0.0, False, 0, 0
                while not done:
                    obs, r, term, trunc, info = env.step(pol)
                    tot += r
                    steps += 1
                    hos += info["handovers"]
                    done = term or trunc
                got = [round(tot, 9), steps, hos, round(info["distance"], 6), info["rlf"], first,
                       [round(x, 6) for x in obs.tolist()]]
                self.assertEqual(got, expected, f"policy {pol} seed {seed}")

    def test_broker_fingerprint(self):
        fp = json.loads((DATA / "data_legacy_broker_fingerprint.json").read_text())
        for seed, exp in fp.items():
            core = BrokerCore()
            core.handle({"cmd": "reset", "seed": int(seed)})
            core.on_log_line("2026-10-14T18:54:30.0 [RRC    ] [I] Rx SRB1 PDU, rnti=0x46 - "
                             "rrcConnectionSetupComplete (20 B)", 0)
            core.on_samples(SAMPLES_PER_MS)
            core.handle({"cmd": "start"})
            for k, step in enumerate(exp["trace"]):
                core.on_samples(SAMPLES_PER_MS * 500)
                o = core.handle({"cmd": "observe"})
                got = [round(o["distance"], 6), [round(x, 6) for x in o["rsrp"]],
                       [round(x, 6) for x in o["sinr"]], [round(g, 9) for g in core.gains], o["summary"]["rlf"]]
                self.assertEqual(got, step, f"seed {seed} step {k}")
            self.assertEqual(round(core.motion.speed_mps, 9), exp["speed"])


if __name__ == "__main__":
    unittest.main()
