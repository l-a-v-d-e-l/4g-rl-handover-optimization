import unittest
import warnings

import numpy as np

from handover.config import TTT_MS
from handover.surrogate import SurrogateHandoverEnv


def run_episode(env, policy, seed, speed=None):
    env.reset(seed=seed, options={"speed": speed} if speed else None)
    total, done, info = 0.0, False, {}
    while not done:
        a = policy(env) if callable(policy) else policy
        _, r, term, trunc, info = env.step(a)
        total += r
        done = term or trunc
    return total, info


class TestSurrogate(unittest.TestCase):
    def test_gym_api(self):
        from stable_baselines3.common.env_checker import check_env
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            check_env(SurrogateHandoverEnv())

    def test_seed_reproducible(self):
        env = SurrogateHandoverEnv()
        self.assertEqual(run_episode(env, (3, 8), seed=11), run_episode(env, (3, 8), seed=11))

    def test_never_handing_over_ends_in_rlf(self):
        _, info = run_episode(SurrogateHandoverEnv(), (15, 15), seed=1)
        self.assertTrue(info["rlf"])

    def test_constant_reconfiguration_blocks_long_ttt(self):
        # Alternating between two 1024/1280 ms configs restarts the TTT timer
        # every 500 ms, so no handover can ever trigger (H17).
        env = SurrogateHandoverEnv()
        ttt_a, ttt_b = TTT_MS.index(1024), TTT_MS.index(1280)
        flip = {"k": 0}

        def policy(_):
            flip["k"] += 1
            return (0, ttt_a if flip["k"] % 2 else ttt_b)

        hos = 0
        env.reset(seed=3)
        done = False
        while not done:
            _, _, term, trunc, info = env.step(policy(env))
            hos += info["handovers"]
            done = term or trunc
        self.assertEqual(hos, 0)
        self.assertTrue(info["rlf"])

    def test_baseline_mostly_succeeds(self):
        env = SurrogateHandoverEnv()
        succ = [run_episode(env, (3, 8), seed=s)[1]["success"] for s in range(30)]
        self.assertGreater(np.mean(succ), 0.9)


if __name__ == "__main__":
    unittest.main()
