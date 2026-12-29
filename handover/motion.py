"""UE motion along the route (arc length s in metres).

Both the surrogate and the broker advance motion in the same TICK_S steps, so
for a given episode seed they produce the same trajectory.

constant: one speed per episode, drawn first from the episode RNG (this keeps
          the original 2-cell scenario bit-identical, see
          tests/test_legacy_regression.py).
variable: random segments (stop / pedestrian / urban / fast) with bounded
          acceleration, drawn from a child RNG seeded from the episode RNG.
"""
import numpy as np

from .config import MotionConfig


class Motion:
    def __init__(self, cfg: MotionConfig = None):
        self.cfg = cfg or MotionConfig()
        self.speed_mps = 0.0
        self.segment = "constant"

    def new_episode(self, rng: np.random.Generator, speed_mps: float = None):
        c = self.cfg
        if c.kind == "constant":
            self.speed_mps = float(speed_mps if speed_mps is not None
                                   else rng.uniform(c.speed_min_mps, c.speed_max_mps))
            self.segment = "constant"
            return self.speed_mps
        if c.kind != "variable":
            raise ValueError(f"unknown motion kind {c.kind!r}")
        self._rng = np.random.default_rng(int(rng.integers(2**63)))
        self._probs = np.array([seg[1] for seg in c.segments], dtype=float)
        self._probs /= self._probs.sum()
        self._t = 0.0
        self._seg_end = 0.0
        self.speed_mps = 0.0
        self._target = 0.0
        if speed_mps is not None:            # optional fixed start speed
            self.speed_mps = self._target = float(speed_mps)
        self._next_segment()
        return self.speed_mps

    def _next_segment(self):
        name, _, (v_lo, v_hi), (d_lo, d_hi) = self.cfg.segments[self._rng.choice(len(self.cfg.segments), p=self._probs)]
        self.segment = name
        self._target = float(self._rng.uniform(v_lo, v_hi)) if v_hi > v_lo else float(v_lo)
        self._seg_end = self._t + float(self._rng.uniform(d_lo, d_hi))

    def advance(self, s, dt, route_m):
        """Move dt seconds from arc length s; returns the new arc length."""
        if self.cfg.kind == "constant":
            return min(route_m, s + self.speed_mps * dt)
        self._t += dt
        if self._t >= self._seg_end:
            self._next_segment()
        dv = self._target - self.speed_mps
        dv = max(-self.cfg.decel_mps2 * dt, min(self.cfg.accel_mps2 * dt, dv))
        self.speed_mps = max(0.0, self.speed_mps + dv)
        return min(route_m, s + self.speed_mps * dt)
