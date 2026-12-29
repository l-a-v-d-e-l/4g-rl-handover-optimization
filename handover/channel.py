"""Large-scale channel along the route: path loss + spatially consistent
log-normal shadowing, for any number of sites on a 2-D plane.

The UE position is described by its arc length s along the route polyline.
Shadowing is drawn once per episode for every site as an AR(1) field over s
(1 m grid, rho = exp(-1 m / d_corr)) and interpolated. The channel is
therefore a pure function of (seed, s): the broker, which advances in uneven
radio-time ticks, and the surrogate see exactly the same signal levels for
the same episode seed.

Shadowing is correlated along the UE's path, not in 2-D space; that is all a
single UE moving along one route ever samples.
"""
import math
from dataclasses import dataclass

import numpy as np

from .config import ChannelConfig


@dataclass
class LinkState:
    distance_m: float     # arc length s along the route
    rsrp_dbm: tuple       # one entry per cell
    sinr_db: tuple        # per cell; all other cells interfere
    xy: tuple = (0.0, 0.0)

    def serving(self, cell):
        return self.rsrp_dbm[cell], self.sinr_db[cell]

    def best_neighbour(self, cell):
        others = [i for i in range(len(self.rsrp_dbm)) if i != cell]
        return max(others, key=lambda i: self.rsrp_dbm[i])


class Route:
    """Polyline parametrised by arc length."""

    def __init__(self, waypoints):
        self.points = [tuple(map(float, p)) for p in waypoints]
        self._segs = []           # (s_start, x0, y0, ux, uy, length)
        s = 0.0
        for (x0, y0), (x1, y1) in zip(self.points[:-1], self.points[1:]):
            length = math.dist((x0, y0), (x1, y1))
            self._segs.append((s, x0, y0, (x1 - x0) / length, (y1 - y0) / length, length))
            s += length
        self.length = s

    def position(self, s):
        for s0, x0, y0, ux, uy, length in self._segs:
            if s <= s0 + length:
                break
        d = s - s0
        return (x0 + ux * d, y0 + uy * d)


class Channel:
    def __init__(self, cfg: ChannelConfig = None):
        self.cfg = cfg or ChannelConfig()
        self.route = Route(self.cfg.route)
        self.n_cells = self.cfg.n_cells
        self._shadow = np.zeros((self.n_cells, 2))
        self._noise_mw = 10 ** (self.cfg.noise_per_re_dbm / 10)

    def new_episode(self, rng: np.random.Generator):
        c = self.cfg
        n = int(math.ceil(self.route.length)) + 2
        rho = math.exp(-1.0 / c.shadow_decorr_m)
        innov = rng.normal(0.0, c.shadow_sigma_db * math.sqrt(1 - rho * rho), size=(self.n_cells, n))
        field = np.empty((self.n_cells, n))
        field[:, 0] = rng.normal(0.0, c.shadow_sigma_db, size=self.n_cells)
        for i in range(1, n):
            field[:, i] = rho * field[:, i - 1] + innov[:, i]
        self._shadow = field

    def _shadow_at(self, cell, s):
        f = self._shadow[cell]
        x = min(max(s, 0.0), len(f) - 1.000001)
        i = int(x)
        w = x - i
        return (1 - w) * f[i] + w * f[i + 1]

    def _rsrp(self, cell, s, xy):
        c = self.cfg
        sx, sy = c.sites[cell]
        dist = max(c.min_distance_m, math.hypot(sx - xy[0], sy - xy[1]))
        pl = c.pl_intercept_db + c.pl_slope_db * math.log10(dist)
        r = c.tx_power_per_re_dbm - pl + self._shadow_at(cell, s)
        return min(c.rsrp_max_dbm, max(c.rsrp_min_dbm, r))

    def state(self, s) -> LinkState:
        xy = self.route.position(s)
        rsrp = tuple(self._rsrp(i, s, xy) for i in range(self.n_cells))
        p = [10 ** (r / 10) for r in rsrp]
        sinr = tuple(10 * math.log10(p[i] / (sum(p[j] for j in range(self.n_cells) if j != i) + self._noise_mw))
                     for i in range(self.n_cells))
        return LinkState(s, rsrp, sinr, xy)

    def iq_gain(self, rsrp_dbm):
        """Amplitude scaling the broker applies to a cell's IQ stream so that the
        UE sees the RSRP *difference* between cells correctly (ZMQ has no noise,
        so only relative levels matter to srsUE)."""
        return 10 ** ((rsrp_dbm - self.cfg.rsrp_max_dbm) / 20.0)


def shannon_throughput_mbps(sinr_db, reward_cfg):
    sinr_lin = 10 ** (sinr_db / 10)
    t = reward_cfg.shannon_efficiency * reward_cfg.bandwidth_mhz * math.log2(1 + sinr_lin)
    return min(t, reward_cfg.throughput_cap_mbps)
