"""Paired comparison of handover policies on identical episodes (same seeds).

  python3 scripts/benchmark.py --scenario corner4_var --episodes 300
  python3 scripts/benchmark.py --scenario corner4_var --model models/runs/x/final.zip
  python3 scripts/benchmark.py --scenario corner4_var --grid      # adaptation headroom
  python3 scripts/benchmark.py --env srsran --episodes 15 --model ...   # live testbed (legacy only)

--grid answers "is there anything for RL to learn here?":
  1. every fixed (A3, TTT) pair is evaluated -> best fixed configuration;
  2. a speed-adaptive policy (one pair per *current*-speed bin, ideal speed) is
     optimised by coordinate ascent starting from the best fixed pair;
  3. both are selected on search seeds and reported on separate evaluation
     seeds, so the headroom is not inflated by picking winners in-sample.
If the adaptive policy cannot beat the best fixed one, no policy that only
reacts to speed can; RL would need information beyond speed to help.
"""
import _bootstrap  # noqa: F401  (makes `handover` importable)
import argparse
import csv
import os
from multiprocessing import Pool

import numpy as np

from handover import scenarios
from handover.config import N_A3, TTT_MS
from handover.paths import RESULTS_DIR
from handover.policies import (FixedPolicy, ModelPolicy, RandomPolicy, SpeedBinPolicy, SpeedScaledTTT,
                               baseline_3gpp)

SPEED_EDGES = (3.0, 15.0, 25.0)        # stop/pedestrian | urban | fast | very fast
GRID_TTT_MS = (0, 40, 100, 160, 256, 320, 480, 640, 1024)


def make_env(kind, scenario):
    if kind == "surrogate":
        from handover.surrogate import SurrogateHandoverEnv
        return SurrogateHandoverEnv(scenarios.get(scenario))
    if scenario != "legacy":
        raise SystemExit("the live testbed only runs the 'legacy' 2-cell scenario")
    from handover.env import RLHandoverEnv
    return RLHandoverEnv()


def run_episode(env, policy, seed):
    obs, info = env.reset(seed=seed)
    policy.reset(info)
    ep = dict(ret=0.0, ho=0, pp=0, reconf=0, tput=0.0, steps=0)
    done = False
    while not done:
        obs, r, term, trunc, info = env.step(policy(obs, info))
        ep["ret"] += r
        ep["ho"] += info["handovers"]
        ep["pp"] += info["ping_pongs"]
        ep["reconf"] += int(info["reconfigured"])
        ep["tput"] += info["mean_throughput_mbps"]
        ep["steps"] += 1
        done = term or trunc
    ep.update(rlf=int(info["rlf"]), success=int(info["success"]), tput=ep["tput"] / ep["steps"])
    return ep


def summarize(name, eps):
    ret = np.array([e["ret"] for e in eps])
    ci = 1.96 * ret.std(ddof=1) / np.sqrt(len(ret)) if len(ret) > 1 else 0.0
    return dict(policy=name, episodes=len(eps), return_mean=ret.mean(), return_ci95=ci,
                success=np.mean([e["success"] for e in eps]), rlf=np.mean([e["rlf"] for e in eps]),
                ho_per_ep=np.mean([e["ho"] for e in eps]), pp_per_ep=np.mean([e["pp"] for e in eps]),
                reconf_per_ep=np.mean([e["reconf"] for e in eps]), tput_mbps=np.mean([e["tput"] for e in eps]))


def print_table(rows):
    cols = ["policy", "return_mean", "return_ci95", "success", "rlf", "ho_per_ep", "pp_per_ep",
            "reconf_per_ep", "tput_mbps"]
    print("| " + " | ".join(cols) + " |")
    print("|" + "---|" * len(cols))
    for r in rows:
        print("| " + " | ".join(f"{r[c]:.3f}" if isinstance(r[c], float) else str(r[c]) for c in cols) + " |")


def write_csv(rows, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"\nwrote {path}")


# --- parallel evaluation of many policies on the same seeds -----------------
_ENV = None


def _init_worker(scenario):
    global _ENV
    from handover.surrogate import SurrogateHandoverEnv
    _ENV = SurrogateHandoverEnv(scenarios.get(scenario))


def _returns(job):
    """job = (policy, seeds) -> per-episode returns."""
    policy, seeds = job
    return np.array([run_episode(_ENV, policy, s)["ret"] for s in seeds])


def grid_study(scenario, search_seeds, eval_seeds, workers):
    configs = [(a3, TTT_MS.index(t)) for a3 in range(N_A3) for t in GRID_TTT_MS]
    with Pool(workers, initializer=_init_worker, initargs=(scenario,)) as pool:
        def evaluate(policies, seeds):
            return pool.map(_returns, [(p, seeds) for p in policies])

        fixed = evaluate([FixedPolicy(*c) for c in configs], search_seeds)
        best_fixed = configs[int(np.argmax([r.mean() for r in fixed]))]

        # Coordinate ascent over speed bins, starting from the best fixed pair.
        actions = [best_fixed] * (len(SPEED_EDGES) + 1)
        current = fixed[configs.index(best_fixed)].mean()
        for rnd in range(2):
            improved = False
            for b in range(len(actions)):
                cands = []
                for c in configs:
                    trial = list(actions)
                    trial[b] = c
                    cands.append(SpeedBinPolicy(SPEED_EDGES, trial))
                res = evaluate(cands, search_seeds)
                k = int(np.argmax([r.mean() for r in res]))
                if res[k].mean() > current + 1e-9:
                    actions, current, improved = list(cands[k].actions), res[k].mean(), True
            print(f"  search round {rnd + 1}: speed-bin actions {actions} -> {current:.2f} (search seeds)")
            if not improved:
                break

        final = [FixedPolicy(*best_fixed, name="best fixed"),
                 SpeedBinPolicy(SPEED_EDGES, actions, name="speed-adaptive bound"),
                 baseline_3gpp(), SpeedScaledTTT()]
        held = evaluate(final, eval_seeds)

    names = [p.name for p in final]
    gap = held[1] - held[0]
    print(f"\nScenario {scenario}: selected on {len(search_seeds)} seeds, reported on {len(eval_seeds)} other seeds")
    for n, r in zip(names, held):
        print(f"  {n:28s} return {r.mean():8.2f} ± {1.96 * r.std(ddof=1) / np.sqrt(len(r)):.2f}")
    print(f"  best fixed = A3 {best_fixed[0]} dB, TTT {TTT_MS[best_fixed[1]]} ms; "
          f"speed bins {SPEED_EDGES} m/s -> {[(a, TTT_MS[t]) for a, t in actions]}")
    print(f"  adaptation headroom over best fixed: {gap.mean():.2f} ± {1.96 * gap.std(ddof=1) / np.sqrt(len(gap)):.2f}"
          f" per episode ({100 * gap.mean() / abs(held[0].mean()):.1f} %)")
    return [dict(scenario=scenario, policy=n, return_mean=r.mean(),
                 return_ci95=1.96 * r.std(ddof=1) / np.sqrt(len(r))) for n, r in zip(names, held)] + \
           [dict(scenario=scenario, policy="headroom", return_mean=gap.mean(),
                 return_ci95=1.96 * gap.std(ddof=1) / np.sqrt(len(gap)))]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--env", choices=["surrogate", "srsran"], default="surrogate")
    ap.add_argument("--scenario", choices=scenarios.NAMES, default="legacy")
    ap.add_argument("--episodes", type=int, default=200)
    ap.add_argument("--seed0", type=int, default=10_000, help="evaluation seeds are seed0..seed0+episodes-1")
    ap.add_argument("--model", action="append", default=[], help="PPO .zip to evaluate (repeatable)")
    ap.add_argument("--fixed", action="append", default=[], help="extra fixed policy 'A3_dB,TTT_ms'")
    ap.add_argument("--grid", action="store_true", help="best fixed config and speed-adaptive headroom")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    eval_seeds = list(range(args.seed0, args.seed0 + args.episodes))
    if args.grid:
        if args.env != "surrogate":
            ap.error("--grid runs thousands of episodes; use the surrogate")
        search_seeds = list(range(50_000, 50_000 + args.episodes))
        rows = grid_study(args.scenario, search_seeds, eval_seeds, args.workers)
        write_csv(rows, args.out or str(RESULTS_DIR / f"headroom_{args.scenario}.csv"))
        return

    env = make_env(args.env, args.scenario)
    policies = [baseline_3gpp(), SpeedScaledTTT(), RandomPolicy(seed=1)]
    for spec in args.fixed:
        a3, ttt = (int(x) for x in spec.split(","))
        policies.append(FixedPolicy(a3, TTT_MS.index(ttt)))
    policies += [ModelPolicy(p) for p in args.model]

    rows = [summarize(pol.name, [run_episode(env, pol, s) for s in eval_seeds]) for pol in policies]
    print_table(rows)
    write_csv(rows, args.out or str(RESULTS_DIR / f"benchmark_{args.env}_{args.scenario}.csv"))
    env.close()


if __name__ == "__main__":
    main()
