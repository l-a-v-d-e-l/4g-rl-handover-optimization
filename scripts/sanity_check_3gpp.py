"""Pre-flight gate for the live testbed: run the fixed 3GPP policy and check
that the measurement pipeline actually sees the UE, its handovers and a
moving radio clock before any long training run (see H04: Phase 9.2 trained
for 8.6 h on empty logs).

  python3 scripts/sanity_check_3gpp.py 15
"""
import _bootstrap  # noqa: F401  (makes `handover` importable)
import os
import sys
import time

import numpy as np

from handover.env import RLHandoverEnv
from handover.paths import ENB0_LOG, ENB1_LOG, LOG_DIR
from handover.policies import baseline_3gpp
from handover.surrogate import SurrogateHandoverEnv


def run(env, policy, seeds):
    rows = []
    for seed in seeds:
        t0 = time.monotonic()
        obs, info = env.reset(seed=seed)
        reset_s = time.monotonic() - t0
        hos = steps = 0
        done = False
        t1 = time.monotonic()
        while not done:
            obs, r, term, trunc, info = env.step(policy(obs, info))
            hos += info["handovers"]
            steps += 1
            done = term or trunc
        rows.append(dict(seed=seed, steps=steps, ho=hos, success=info["success"], rlf=info["rlf"],
                         stack_rlf=info.get("stack_rlf", False), reset_s=reset_s,
                         step_wall_s=(time.monotonic() - t1) / steps, radio_rate=info.get("radio_rate")))
    return rows


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    seeds = list(range(20_000, 20_000 + n))
    policy = baseline_3gpp()
    print(f"Pre-flight sanity gate: {policy.name}, {n} episodes (seeds {seeds[0]}..{seeds[-1]})", flush=True)

    csv_path = os.path.join(LOG_DIR, "sanity_check.csv")
    if os.path.exists(csv_path):
        os.remove(csv_path)   # one gate run per file; StepLogger appends
    env = RLHandoverEnv(log_file=csv_path)
    try:
        live = run(env, policy, seeds)
    finally:
        env.close()
    for r in live:
        print(f"seed {r['seed']}: steps={r['steps']:3d} HO={r['ho']} success={r['success']!s:5} "
              f"rlf={r['rlf']!s:5} stack_rlf={r['stack_rlf']!s:5} reset={r['reset_s']:.1f}s "
              f"wall/step={r['step_wall_s']:.2f}s", flush=True)

    # Same seeds in the surrogate: the channel is identical, so large gaps
    # point at the UE/eNB timing assumptions (calibrate them) or at bugs.
    sur = run(SurrogateHandoverEnv(), policy, seeds)

    def pct(rows, key):
        return 100.0 * np.mean([bool(r[key]) for r in rows])

    ho_live = sum(r["ho"] for r in live)
    rates = [r["radio_rate"] for r in live if r["radio_rate"]]
    print("\n" + "=" * 64)
    print(f"{'':24s}{'testbed':>12s}{'surrogate':>12s}")
    print(f"{'success %':24s}{pct(live, 'success'):12.1f}{pct(sur, 'success'):12.1f}")
    print(f"{'RLF %':24s}{pct(live, 'rlf'):12.1f}{pct(sur, 'rlf'):12.1f}")
    print(f"{'handovers / episode':24s}{ho_live / n:12.2f}{sum(r['ho'] for r in sur) / n:12.2f}")
    print(f"stack RLF episodes (UE lost in srsRAN): {sum(r['stack_rlf'] for r in live)}")
    print(f"mean reset time: {np.mean([r['reset_s'] for r in live]):.1f} s, "
          f"wall time per 0.5 s radio step: {np.mean([r['step_wall_s'] for r in live]):.2f} s")
    if rates:
        print(f"radio time / wall time: {np.mean(rates):.2f} (1.0 = real time)")
    print(f"enb0.log {os.path.getsize(ENB0_LOG) if os.path.exists(ENB0_LOG) else 0} B, "
          f"enb1.log {os.path.getsize(ENB1_LOG) if os.path.exists(ENB1_LOG) else 0} B")
    print("=" * 64)
    ok = ho_live > 0 and not any(r["stack_rlf"] for r in live)
    print(">>> [GATE PASSED] <<<" if ok else ">>> [GATE FAILED] inspect logs/ before training <<<")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
