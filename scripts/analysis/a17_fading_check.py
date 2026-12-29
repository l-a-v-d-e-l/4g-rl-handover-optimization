"""Diagnostic behind Deney 17 (open issue A17, academic decisions J1-J3).
handover/ code is not modified: a subclass perturbs only the UE *measurement*
path; RLF and throughput still use the mean (large-scale) SINR (J3).

Measurement path per cell, every 10 ms tick:
    large-scale RSRP (path loss + shadowing, decorrelation 25 m at 0.5 -> J1)
    x fast-fading power gain (Rayleigh, Clarke sum of sinusoids, Doppler from
      the current UE speed; average of N_f independent frequency branches)
    -> L1: linear average over the 200 ms measurement period
    -> + Gaussian error, sigma dB (J2: 1.216 dB from TS 36.133 +-2 dB @ 90 %)
    -> L3 filter (k = 4) -> A3 / TTT  (unchanged surrogate logic)

  python3 scripts/analysis/a17_fading_check.py selftest
  python3 scripts/analysis/a17_fading_check.py run --out results/deney17   # ~2 h, 18 workers
  python3 scripts/analysis/a17_fading_check.py report --out results/deney17
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import argparse  # noqa: E402
import math  # noqa: E402
from dataclasses import replace  # noqa: E402
from multiprocessing import Pool  # noqa: E402

import numpy as np  # noqa: E402

from handover import scenarios  # noqa: E402
from handover.config import TICK_S, TTT_MS  # noqa: E402
from handover.surrogate import SurrogateHandoverEnv  # noqa: E402

CARRIER_HZ = 2.6e9
LIGHT_MPS = 3.0e8
N_SINUSOIDS = 16
DECORR_J1_M = 25.0 / math.log(2.0)     # correlation 0.5 at 25 m (TR 36.839 Table 5.2.3.1)

# name: (shadow decorrelation m, fading on, N_f, sigma dB)
CONDITIONS = {
    "a50": (50.0, False, 0, 0.0),        # Deney 15 model (link to earlier results)
    "a": (DECORR_J1_M, False, 0, 0.0),   # reference with J1
    "b": (DECORR_J1_M, False, 0, 1.216),  # measurement error only
    "c": (DECORR_J1_M, True, 5, 0.0),    # fast fading only
    "d": (DECORR_J1_M, True, 5, 1.216),  # main: fading + error
    "e": (DECORR_J1_M, True, 1, 1.216),  # sensitivity: flat fading (worst case)
}
# name: (scenario, fixed speed m/s or None)
SPEEDS = {"v2": ("corner4_const", 2.0), "v11": ("corner4_const", 11.0),
          "v27": ("corner4_const", 27.0), "var": ("corner4_var", None)}
A3S = (0, 1, 2, 3, 4, 5, 6, 8)
CONFIGS = [(a, t) for a in A3S for t in range(len(TTT_MS))]
SEEDS = list(range(10_000, 10_150))      # first half selects, second half reports


class FadingRayleigh:
    """Clarke/Jakes sum-of-sinusoids per (cell, branch); phases accumulate so a
    changing speed stays continuous. Returns the mean power gain over branches."""

    def __init__(self, rng, n_cells, n_branches):
        shape = (n_cells, n_branches, N_SINUSOIDS)
        self.cos_alpha = np.cos(rng.uniform(0.0, 2 * math.pi, size=shape))
        self.phase = rng.uniform(0.0, 2 * math.pi, size=shape)

    def advance(self, speed_mps, dt):
        fd = speed_mps * CARRIER_HZ / LIGHT_MPS
        self.phase += 2 * math.pi * fd * dt * self.cos_alpha
        h = np.exp(1j * self.phase).sum(axis=2) / math.sqrt(N_SINUSOIDS)
        return (np.abs(h) ** 2).mean(axis=1)          # per cell, mean power 1


class MeasEnv(SurrogateHandoverEnv):
    def __init__(self, cfg, fading, n_branches, sigma_db):
        super().__init__(cfg)
        self.fading, self.n_branches, self.sigma_db = fading, n_branches, sigma_db

    def reset(self, seed=None, options=None):
        out = super().reset(seed=seed, options=options)
        rng = np.random.default_rng((seed or 0) + 7_777_777)
        self._err_rng = rng
        self._fade = FadingRayleigh(rng, self.channel.n_cells, self.n_branches) if self.fading else None
        self._l1_sum = np.zeros(self.channel.n_cells)
        self._l1_n = 0
        return out

    def _ue_tick(self):
        perturbed = self.fading or self.sigma_db > 0
        if not perturbed:
            return super()._ue_tick()
        true_link = self.link
        if self.fading:
            gain = self._fade.advance(self.motion.speed_mps, TICK_S)
            self._l1_sum += 10 ** (np.asarray(true_link.rsrp_dbm) / 10.0) * gain
            self._l1_n += 1
        if self.t >= self._next_meas - 1e-9:
            if self.fading:
                meas = 10 * np.log10(self._l1_sum / max(self._l1_n, 1))
                self._l1_sum[:] = 0.0
                self._l1_n = 0
            else:
                meas = np.asarray(true_link.rsrp_dbm, dtype=float)
            if self.sigma_db > 0:
                meas = meas + self._err_rng.normal(0.0, self.sigma_db, size=meas.shape)
            self.link = replace(true_link, rsrp_dbm=tuple(float(x) for x in meas))
            try:
                return super()._ue_tick()
            finally:
                self.link = true_link
        return super()._ue_tick()


_ENV = None
_SPEED = None


def _init(cond, speed_key):
    global _ENV, _SPEED
    decorr, fading, nb, sigma = CONDITIONS[cond]
    scen, _SPEED = SPEEDS[speed_key]
    cfg = scenarios.get(scen)
    cfg = replace(cfg, channel=replace(cfg.channel, shadow_decorr_m=decorr))
    _ENV = MeasEnv(cfg, fading, nb, sigma)


def _run(cfg):
    out = []
    for s in SEEDS:
        _ENV.reset(seed=s, options={"speed": _SPEED} if _SPEED is not None else None)
        ret = ho = pp = steps = 0
        done = False
        while not done:
            _, r, term, trunc, info = _ENV.step(cfg)
            ret += r
            ho += info["handovers"]
            pp += info["ping_pongs"]
            steps += 1
            done = term or trunc
        out.append((ret, ho, pp, int(info["rlf"]), steps))
    return out


def selftest():
    rng = np.random.default_rng(1)
    f = FadingRayleigh(rng, n_cells=2000, n_branches=1)
    v, dt = 10.0, 0.001
    series = np.array([f.advance(v, dt) for _ in range(400)])     # (time, cells)
    print(f"mean power (target 1): {series.mean():.3f}")
    fd = v * CARRIER_HZ / LIGHT_MPS
    # power autocorrelation of a Rayleigh process: J0(2 pi fd tau)^2 (Clarke)
    for lag in (0, 5, 10, 20, 40):
        a = series[:-lag or None] if lag else series
        b = series[lag:]
        c = np.mean((a - 1) * (b - 1)) / np.var(series)
        tau = lag * dt
        j0 = np.mean(np.cos(2 * math.pi * fd * tau * np.cos(np.linspace(0, math.pi, 2001))))
        print(f"lag {tau * 1e3:5.1f} ms: power autocorr {c:+.2f}  theory J0^2 {j0 ** 2:+.2f}")
    for nb in (1, 5):
        for v in (2.0, 27.0):
            f = FadingRayleigh(np.random.default_rng(2), 500, nb)
            samples = np.array([f.advance(v, TICK_S) for _ in range(2000)])
            l1 = 10 * np.log10(samples.reshape(100, 20, -1).mean(axis=1))
            print(f"N_f={nb} v={v:4.1f} m/s: std of 200 ms L1 average = {l1.std():.2f} dB")
    env = MeasEnv(scenarios.get("corner4_const"), True, 5, 1.216)
    env.reset(seed=10_000, options={"speed": 11.0})
    n = 0
    done = False
    while not done:
        *_, term, trunc, info = env.step((3, TTT_MS.index(320)))
        n += 1
        done = term or trunc
    print(f"one episode ok: {n} steps, handovers so far counted per step, rlf={info['rlf']}")


def run(out_dir, workers):
    os.makedirs(out_dir, exist_ok=True)
    order = ["var", "v27", "v11", "v2"]                         # cheap first
    for speed_key in order:
        for cond in CONDITIONS:
            path = os.path.join(out_dir, f"{cond}_{speed_key}.npy")
            if os.path.exists(path):
                continue
            with Pool(workers, initializer=_init, initargs=(cond, speed_key)) as pool:
                res = np.array(pool.map(_run, CONFIGS))          # [config, seed, 5]
            np.save(path, res)
            print(f"done {cond} {speed_key}", flush=True)


def _ci(x):
    return 1.96 * x.std(ddof=1) / math.sqrt(len(x))


def report(out_dir):
    half = len(SEEDS) // 2
    nttt = len(TTT_MS)
    ttt0 = [i for i, (a, t) in enumerate(CONFIGS) if t == 0]
    tttp = [i for i, (a, t) in enumerate(CONFIGS) if t > 0]
    for cond in CONDITIONS:
        print(f"\n=== condition {cond} {CONDITIONS[cond]}")
        per_step = {}
        for speed_key in SPEEDS:
            path = os.path.join(out_dir, f"{cond}_{speed_key}.npy")
            if not os.path.exists(path):
                print(f"  {speed_key}: missing")
                continue
            r = np.load(path)
            ret = r[:, :, 0]
            sel, rep = ret[:, :half].mean(1), ret[:, half:]
            kb = int(np.argmax(sel))
            k0 = ttt0[int(np.argmax(sel[ttt0]))]
            kp = tttp[int(np.argmax(sel[tttp]))]
            gain = rep[kp] - rep[k0]
            a_best = CONFIGS[kb][0]
            row = " ".join(f"{TTT_MS[t]}:{ret[CONFIGS.index((a_best, t))].mean():.1f}"
                           f"/pp{r[CONFIGS.index((a_best, t)), :, 2].mean():.2f}"
                           f"/rlf{r[CONFIGS.index((a_best, t)), :, 3].mean():.2f}"
                           for t in (0, 3, 6, 7, 8, 9, 11, 12))
            print(f"  {speed_key}: best A3={CONFIGS[kb][0]} TTT={TTT_MS[CONFIGS[kb][1]]} "
                  f"(report {rep[kb].mean():.2f}); best TTT>0 {CONFIGS[kp]} vs best TTT=0 A3={CONFIGS[k0][0]}: "
                  f"TTT benefit {gain.mean():+.2f} ± {_ci(gain):.2f}")
            print(f"     at A3={a_best}: {row}")
            per_step[speed_key] = (ret / r[:, :, 4]).astype(float)   # return per step, comparable across speeds
        fixed = [k for k in ("v2", "v11", "v27") if k in per_step]
        if len(fixed) == 3:
            common_sel = sum(per_step[k][:, :half].mean(1) for k in fixed)
            kc = int(np.argmax(common_sel))
            msg = []
            for k in fixed:
                ps = per_step[k]
                ks = int(np.argmax(ps[:, :half].mean(1)))
                g = ps[ks, half:] - ps[kc, half:]
                msg.append(f"{k}: own {CONFIGS[ks]} vs common {CONFIGS[kc]} "
                           f"{100 * g.mean() / abs(ps[kc, half:].mean()):+.1f} % (±{100 * _ci(g) / abs(ps[kc, half:].mean()):.1f})")
            print("  speed-specific vs common best (per-step return): " + "; ".join(msg))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["selftest", "run", "report"])
    ap.add_argument("--out", default="results/deney17")
    ap.add_argument("--workers", type=int, default=18)
    args = ap.parse_args()
    if args.mode == "selftest":
        selftest()
    elif args.mode == "run":
        run(args.out, args.workers)
    else:
        report(args.out)


if __name__ == "__main__":
    main()
