"""Reference policies every RL result must be compared against.

Interface: policy.reset(info) at episode start, then policy(obs, info) every
step, where info is the latest info dict from the environment (reset info at
the first step). Both environments put the UE's current speed in info.
"""
import bisect

import numpy as np

from .config import BASELINE_ACTION, N_A3, N_TTT, TTT_MS


class FixedPolicy:
    def __init__(self, a3_db, ttt_idx, name=None):
        self.action = (int(a3_db), int(ttt_idx))
        self.name = name or f"fixed(A3={a3_db},TTT={TTT_MS[ttt_idx]})"

    def reset(self, info):
        pass

    def __call__(self, obs, info=None):
        return self.action


def baseline_3gpp():
    return FixedPolicy(*BASELINE_ACTION, name="3gpp(A3=3,TTT=320)")


class SpeedBinPolicy:
    """Chooses (A3, TTT) from the UE's *current* speed bin. With the ideal
    speed this is the speed-adaptive upper bound used for headroom."""

    def __init__(self, edges, actions, name="speed-bin"):
        assert len(actions) == len(edges) + 1
        self.edges, self.actions, self.name = list(edges), [tuple(a) for a in actions], name

    def reset(self, info):
        pass

    def __call__(self, obs, info=None):
        return self.actions[bisect.bisect_right(self.edges, info["speed"])]


class SpeedScaledTTT(SpeedBinPolicy):
    """3GPP mobility-state scaling (TS 36.331 speedStateScaleFactors) with an
    *ideal* speed estimate: TTT x1 / x0.75 / x0.5 for normal / medium / high."""

    def __init__(self, a3_db=3, base_ttt_ms=320, medium_mps=15.0, high_mps=25.0):
        def ttt(sf):
            return min(range(N_TTT), key=lambda i: abs(TTT_MS[i] - sf * base_ttt_ms))
        super().__init__([medium_mps, high_mps], [(a3_db, ttt(1.0)), (a3_db, ttt(0.75)), (a3_db, ttt(0.5))],
                         name="3gpp-speed-scaled-TTT")


class RandomPolicy:
    name = "random"

    def __init__(self, seed=0):
        self.rng = np.random.default_rng(seed)

    def reset(self, info):
        pass

    def __call__(self, obs, info=None):
        return (int(self.rng.integers(N_A3)), int(self.rng.integers(N_TTT)))


class ModelPolicy:
    def __init__(self, path):
        from stable_baselines3 import PPO
        self.model = PPO.load(path, device="cpu")
        self.name = f"ppo({path})"

    def reset(self, info):
        pass

    def __call__(self, obs, info=None):
        a, _ = self.model.predict(obs, deterministic=True)
        return (int(a[0]), int(a[1]))
