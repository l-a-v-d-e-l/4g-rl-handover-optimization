"""Diagnostics behind Deney 15 (docs/deney_kayitlari.md), surrogate only.

  python3 scripts/analysis/fixed_sweep.py sweep --scenario corner4_var
  python3 scripts/analysis/fixed_sweep.py churn

sweep: every fixed (A3, TTT) pair on the same episodes. The best pair is
  chosen on the first half of the seeds and reported on the second half,
  next to the per-episode hindsight best (the exact best fixed pair of each
  episode; the surrogate is deterministic for a given seed). That is an upper
  bound for any policy that keeps one configuration per episode, and an
  optimistic one: it knows the whole shadowing realisation in advance.
churn: how often the configuration changes decides whether handovers happen
  at all, because every reconfiguration restarts the UE's TTT timer.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import _bootstrap  # noqa: E402,F401  (makes `handover` importable)
import argparse  # noqa: E402
from multiprocessing import Pool  # noqa: E402

import numpy as np  # noqa: E402

from handover import scenarios  # noqa: E402
from handover.config import N_A3, N_TTT, TTT_MS  # noqa: E402
from handover.surrogate import SurrogateHandoverEnv  # noqa: E402

CONFIGS = [(a3, t) for a3 in range(N_A3) for t in range(N_TTT)]
_ENV = None
_SEEDS = None


def run_episode(env, seed, policy):
    """policy(step_index) -> action. Returns (return, handovers, ping-pongs, rlf)."""
    env.reset(seed=seed)
    ret = ho = pp = k = 0
    done = False
    while not done:
        _, r, term, trunc, info = env.step(policy(k))
        ret += r
        ho += info["handovers"]
        pp += info["ping_pongs"]
        k += 1
        done = term or trunc
    return ret, ho, pp, int(info["rlf"])


def _init(scenario, seeds):
    global _ENV, _SEEDS
    _ENV, _SEEDS = SurrogateHandoverEnv(scenarios.get(scenario)), seeds


def _fixed(cfg):
    return [run_episode(_ENV, s, lambda k: cfg) for s in _SEEDS]


def ci95(x):
    return 1.96 * x.std(ddof=1) / np.sqrt(len(x))


def sweep(scenario, episodes, seed0, workers):
    seeds = list(range(seed0, seed0 + episodes))
    with Pool(workers, initializer=_init, initargs=(scenario, seeds)) as pool:
        res = np.array(pool.map(_fixed, CONFIGS))        # [config, seed, 4]
    ret, half = res[:, :, 0], episodes // 2
    kb = int(ret[:, :half].mean(1).argmax())             # selected on the first half
    held = ret[:, half:]
    best, hind = held[kb], held.max(0)
    gap = hind - best
    k3 = 3 * N_TTT + TTT_MS.index(320)
    a3 = kb // N_TTT
    print(f"{scenario}: best fixed A3={a3} dB TTT={TTT_MS[kb % N_TTT]} ms "
          f"(chosen on {half} seeds, reported on {episodes - half} others)")
    print(f"  best fixed {best.mean():.2f} ± {ci95(best):.2f} | 3GPP(3 dB, 320 ms) {held[k3].mean():.2f} | "
          f"per-episode hindsight best {hind.mean():.2f}")
    print(f"  hindsight gap {gap.mean():.2f} ± {ci95(gap):.2f} ({100 * gap.mean() / best.mean():.1f} %), "
          f"median {np.median(gap):.2f}, p90 {np.percentile(gap, 90):.2f}")
    print(f"  at A3={a3} dB, TTT -> return / HO / ping-pong / RLF rate (all seeds):")
    for t in range(N_TTT):
        r = res[a3 * N_TTT + t]
        print(f"    {TTT_MS[t]:5d} ms  {r[:, 0].mean():7.2f}  {r[:, 1].mean():.2f}  {r[:, 2].mean():.2f}  {r[:, 3].mean():.2f}")


def churn(episodes, seed0):
    env = SurrogateHandoverEnv(scenarios.get("legacy"))
    seeds = range(seed0, seed0 + episodes)
    for ttt_ms in (320, 640):
        t = TTT_MS.index(ttt_ms)
        for name, pol in (("fixed A3=3 dB", lambda k: (3, t)),
                          ("A3 3<->4 dB every step", lambda k: (3 + k % 2, t)),
                          ("A3 3<->4 dB every 4 steps", lambda k: (3 + (k // 4) % 2, t))):
            r = np.array([run_episode(env, s, pol) for s in seeds])
            print(f"TTT {ttt_ms} ms, {name:26s} return {r[:, 0].mean():7.2f}  HO/ep {r[:, 1].mean():.2f}  "
                  f"RLF {100 * r[:, 3].mean():.0f} %")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["sweep", "churn"])
    ap.add_argument("--scenario", choices=scenarios.NAMES, default="legacy")
    ap.add_argument("--episodes", type=int, default=None)
    ap.add_argument("--seed0", type=int, default=10_000)
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    args = ap.parse_args()
    if args.mode == "sweep":
        sweep(args.scenario, args.episodes or 150, args.seed0, args.workers)
    else:
        churn(args.episodes or 100, args.seed0)


if __name__ == "__main__":
    main()
