"""Shared observation vector for env.py and surrogate.py (all in [-1, 1])."""
import numpy as np
from gymnasium import spaces

from .config import STEP_S, N_A3, N_TTT, ScenarioConfig

FEATURES = (
    "rsrp_serving", "rsrp_target", "sinr_serving", "speed", "rsrp_serving_slope",
    "sinr_ema", "prev_a3", "prev_ttt", "distance", "time_since_ho",
)
OBS_DIM = len(FEATURES)
TIME_SINCE_HO_CAP_S = 5.0


def observation_space():
    return spaces.Box(low=-1.0, high=1.0, shape=(OBS_DIM,), dtype=np.float32)


def _scale(x, lo, hi):
    return 2.0 * (x - lo) / (hi - lo) - 1.0


class ObservationBuilder:
    def __init__(self, cfg: ScenarioConfig):
        self.cfg = cfg
        self.reset()

    def reset(self):
        self.prev_rsrp = None
        self.prev_cell = None
        self.sinr_ema = None

    def build(self, rsrp, sinr, serving, speed, distance, prev_action, time_since_ho):
        c = self.cfg.channel
        m = self.cfg.motion
        target = max((i for i in range(len(rsrp)) if i != serving), key=lambda i: rsrp[i])
        rs, rt = rsrp[serving], rsrp[target]
        ss = sinr[serving]
        # The slope is only meaningful within one cell; after a handover the
        # "serving" series jumps to another cell, so restart it.
        if self.prev_rsrp is None or self.prev_cell != serving:
            self.prev_rsrp = rs
        slope = (rs - self.prev_rsrp) / STEP_S
        self.prev_rsrp, self.prev_cell = rs, serving
        self.sinr_ema = ss if self.sinr_ema is None else 0.5 * self.sinr_ema + 0.5 * ss

        a3_idx, ttt_idx = prev_action if prev_action is not None else (0, 0)
        obs = np.array([
            _scale(rs, c.rsrp_min_dbm, c.rsrp_max_dbm),
            _scale(rt, c.rsrp_min_dbm, c.rsrp_max_dbm),
            _scale(ss, -10.0, 30.0),
            _scale(speed, m.speed_min_mps, m.speed_max_mps),
            slope / 15.0,
            _scale(self.sinr_ema, -10.0, 30.0),
            _scale(a3_idx, 0, N_A3 - 1),
            _scale(ttt_idx, 0, N_TTT - 1),
            _scale(distance, 0.0, c.route_m) if self.cfg.include_position else 0.0,
            _scale(min(time_since_ho, TIME_SINCE_HO_CAP_S), 0.0, TIME_SINCE_HO_CAP_S),
        ], dtype=np.float32)
        return np.clip(obs, -1.0, 1.0)
