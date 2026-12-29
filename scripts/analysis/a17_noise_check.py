"""Diagnostic behind Deney 16 (open issue A17); handover/ code is not modified.

Hypothesis (A17): TTT is useless in the surrogate (best TTT = 0 everywhere)
because UE measurements have no error / fast fluctuation. If we add an i.i.d.
Gaussian error (sigma dB) to every UE measurement sample entering the L3
filter (independent per cell and per 200 ms report), TTT should start to
matter: TTT = 0 should give ping-pongs, and the best TTT should move above 0.

Only the UE *measurement* is perturbed; the true SINR used for RLF and
throughput is unchanged.

  python3 scripts/analysis/a17_noise_check.py
"""
import os
import sys
from dataclasses import replace
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import numpy as np  # noqa: E402

from handover import scenarios  # noqa: E402
from handover.config import TTT_MS  # noqa: E402
from handover.surrogate import SurrogateHandoverEnv  # noqa: E402


class NoisyMeasEnv(SurrogateHandoverEnv):
    def __init__(self, cfg, sigma_db, l3_k=None):
        if l3_k is not None:
            cfg = replace(cfg, ue=replace(cfg.ue, l3_filter_k=l3_k))
        super().__init__(cfg)
        self.sigma_db = sigma_db

    def reset(self, seed=None, options=None):
        out = super().reset(seed=seed, options=options)
        self._meas_rng = np.random.default_rng((seed or 0) + 7_777_777)
        return out

    def _ue_tick(self):
        measuring = self.t >= self._next_meas - 1e-9
        if measuring and self.sigma_db > 0:
            true_link = self.link
            noisy = tuple(r + self._meas_rng.normal(0.0, self.sigma_db) for r in true_link.rsrp_dbm)
            self.link = replace(true_link, rsrp_dbm=noisy)
            try:
                return super()._ue_tick()
            finally:
                self.link = true_link
        return super()._ue_tick()


SEEDS = range(10_000, 10_100)
A3S = (2, 3, 4, 6)
_ENV = None


def init(scenario, sigma, k):
    global _ENV
    _ENV = NoisyMeasEnv(scenarios.get(scenario), sigma, k)


def run(cfg):
    out = []
    for s in SEEDS:
        _ENV.reset(seed=s)
        ret = ho = pp = 0
        done = False
        while not done:
            _, r, term, trunc, info = _ENV.step(cfg)
            ret += r
            ho += info["handovers"]
            pp += info["ping_pongs"]
            done = term or trunc
        out.append((ret, ho, pp, int(info["rlf"])))
    return np.array(out).mean(0)


if __name__ == "__main__":
    configs = [(a, t) for a in A3S for t in range(len(TTT_MS))]
    for scenario in ("legacy", "corner4_var"):
        for sigma, k in ((0.0, None), (2.0, None), (4.0, None), (4.0, 0)):
            with Pool(18, initializer=init, initargs=(scenario, sigma, k)) as p:
                res = np.array(p.map(run, configs)).reshape(len(A3S), len(TTT_MS), 4)
            best = np.unravel_index(res[:, :, 0].argmax(), res.shape[:2])
            label = f"{scenario:12s} sigma={sigma:.0f} dB L3k={'4' if k is None else k}"
            print(f"\n{label}: best A3={A3S[best[0]]} dB TTT={TTT_MS[best[1]]} ms return={res[best][0]:.2f}")
            for i, a in enumerate(A3S):
                row = " ".join(f"{TTT_MS[t]}:{res[i, t, 0]:.1f}/pp{res[i, t, 2]:.2f}/rlf{res[i, t, 3]:.2f}"
                               for t in (0, 3, 6, 7, 8, 9, 11, 12))
                print(f"  A3={a}: {row}")
            sys.stdout.flush()
