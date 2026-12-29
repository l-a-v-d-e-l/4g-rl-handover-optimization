"""N-cell geometry, variable motion and the named scenarios."""
import math
import unittest

import numpy as np

from handover import scenarios
from handover.channel import Channel, Route
from handover.config import TICK_S, MotionConfig
from handover.motion import Motion
from handover.surrogate import SurrogateHandoverEnv


class TestRoute(unittest.TestCase):
    def test_l_route_positions(self):
        r = Route(((0, 0), (100, 0), (100, 50)))
        self.assertEqual(r.length, 150.0)
        self.assertEqual(r.position(40.0), (40.0, 0.0))
        self.assertEqual(r.position(120.0), (100.0, 20.0))
        self.assertEqual(r.position(150.0), (100.0, 50.0))


class TestNCellChannel(unittest.TestCase):
    def test_strongest_cell_follows_geometry(self):
        ch = Channel(scenarios.get("corner4_const").channel)
        ch.new_episode(np.random.default_rng(0))
        ch._shadow[:] = 0.0
        L = ch.route.length
        self.assertEqual(np.argmax(ch.state(5.0).rsrp_dbm), 0)        # start near site 0
        self.assertEqual(np.argmax(ch.state(420.0).rsrp_dbm), 1)      # the turn, next to site 1
        self.assertEqual(np.argmax(ch.state(L - 5).rsrp_dbm), 2)      # end near site 2

    def test_sinr_counts_every_other_cell_as_interference(self):
        ch = Channel(scenarios.get("corner4_const").channel)
        ch.new_episode(np.random.default_rng(0))
        st = ch.state(300.0)
        p = [10 ** (r / 10) for r in st.rsrp_dbm]
        noise = 10 ** (ch.cfg.noise_per_re_dbm / 10)
        self.assertAlmostEqual(st.sinr_db[1], 10 * math.log10(p[1] / (p[0] + p[2] + p[3] + noise)))


class TestVariableMotion(unittest.TestCase):
    def test_bounded_acceleration_and_determinism(self):
        cfg = MotionConfig(kind="variable", speed_min_mps=0.0)
        runs = []
        for _ in range(2):
            m = Motion(cfg)
            m.new_episode(np.random.default_rng(5))
            s, v_prev, speeds = 0.0, m.speed_mps, []
            for _ in range(6000):
                s = m.advance(s, TICK_S, 1e9)
                dv = m.speed_mps - v_prev
                self.assertLessEqual(dv, cfg.accel_mps2 * TICK_S + 1e-12)
                self.assertGreaterEqual(dv, -cfg.decel_mps2 * TICK_S - 1e-12)
                v_prev = m.speed_mps
                speeds.append(m.speed_mps)
            runs.append(speeds)
        self.assertEqual(runs[0], runs[1])
        self.assertGreater(max(runs[0]), 15.0)       # reaches urban/fast speeds
        self.assertLess(min(runs[0][500:]), 2.5)     # and stops or walks at some point


class TestScenariosRun(unittest.TestCase):
    def test_every_scenario_finishes_with_baseline(self):
        for name in scenarios.NAMES:
            env = SurrogateHandoverEnv(scenarios.get(name))
            obs, info = env.reset(seed=1)
            self.assertEqual(obs.shape, (10,))
            done, hos = False, 0
            while not done:
                obs, r, term, trunc, info = env.step((3, 8))
                hos += info["handovers"]
                done = term or trunc
            self.assertTrue(info["route_end"] or info["rlf"], name)
            self.assertGreaterEqual(hos, 1, name)


if __name__ == "__main__":
    unittest.main()
