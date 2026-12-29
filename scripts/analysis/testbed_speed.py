"""How fast does the live testbed run, and what does it cost? (decision D14)

Runs the fixed 3GPP policy on the already started testbed and records the
radio/wall ratio, step and reset wall times, and CPU / memory per process.
Seeds and policy equal scripts/sanity_check_3gpp.py, so episodes are comparable.

  python3 scripts/analysis/testbed_speed.py --label prb50 --episodes 5
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import argparse  # noqa: E402
import glob  # noqa: E402
import json  # noqa: E402
import subprocess  # noqa: E402
import threading  # noqa: E402
import time  # noqa: E402
from collections import defaultdict  # noqa: E402

import numpy as np  # noqa: E402

from handover.config import SAMPLE_RATE_HZ  # noqa: E402
from handover.env import RLHandoverEnv  # noqa: E402
from handover.policies import baseline_3gpp  # noqa: E402
from handover.surrogate import SurrogateHandoverEnv  # noqa: E402

HZ = os.sysconf("SC_CLK_TCK")
PAGE_MB = os.sysconf("SC_PAGE_SIZE") / 2**20


def _stat(path):
    """(name, cpu seconds, resident MB) from a /proc stat file."""
    raw = open(path).read()
    name, rest = raw[raw.index("(") + 1:raw.rindex(")")], raw[raw.rindex(")") + 2:].split()
    return name, (int(rest[11]) + int(rest[12])) / HZ, int(rest[21]) * PAGE_MB


def _role(pid, name):
    if name in ("srsenb", "srsue"):
        args = open(f"/proc/{pid}/cmdline").read().split("\0")
        return os.path.basename(args[1]).replace(".conf", "") if len(args) > 1 else name
    if name.startswith("open5gs"):
        return "open5gs"
    if name.startswith("python") and "handover.broker" in open(f"/proc/{pid}/cmdline").read():
        return "broker"
    return None


class Sampler(threading.Thread):
    """1 Hz snapshots of all testbed processes on this machine (every copy)."""

    def __init__(self):
        super().__init__(daemon=True)
        self.stop = threading.Event()
        self.rows = []

    def snapshot(self):
        cpu, rss, threads = {}, defaultdict(float), {}
        for d in glob.glob("/proc/[0-9]*"):
            pid = d[6:]
            try:
                name, t, mem = _stat(f"{d}/stat")
                role = _role(pid, name)
                if role is None:
                    continue
                cpu[role, pid] = t
                rss[role] += mem
                if role == "broker":
                    for th in glob.glob(f"{d}/task/*/stat"):
                        threads[pid, th.split("/")[4]] = _stat(th)[1]
            except (OSError, ValueError, IndexError):
                continue   # process ended while being read
        mhz = [int(open(p).read()) / 1000
               for p in glob.glob("/sys/devices/system/cpu/cpu*/cpufreq/scaling_cur_freq")]
        busy = [int(x) for x in open("/proc/stat").readline().split()[1:9]]
        return dict(t=time.monotonic(), cpu=cpu, rss=dict(rss), threads=threads, mhz_max=max(mhz),
                    idle=(busy[3] + busy[4]) / HZ, total=sum(busy) / HZ)

    def run(self):
        while not self.stop.is_set():
            self.rows.append(self.snapshot())
            self.stop.wait(1.0)

    def summary(self):
        a, b = self.rows[0], self.rows[-1]
        dt = b["t"] - a["t"]
        cores, n = defaultdict(float), defaultdict(int)
        for key, t in b["cpu"].items():
            if key in a["cpu"]:
                cores[key[0]] += (t - a["cpu"][key]) / dt
                n[key[0]] += 1
        threads = sorted(((t - a["threads"][k]) / dt for k, t in b["threads"].items() if k in a["threads"]),
                         reverse=True)
        return dict(cores={k: round(v, 2) for k, v in cores.items()}, processes=dict(n),
                    cores_total=round(sum(cores.values()), 2), rss_mb={k: round(v) for k, v in b["rss"].items()},
                    broker_threads=[round(x, 2) for x in threads[:4]],
                    machine_busy=round(1 - (b["idle"] - a["idle"]) / (b["total"] - a["total"]), 3),
                    max_core_mhz=[round(np.mean([r["mhz_max"] for r in self.rows])),
                                  round(min(r["mhz_max"] for r in self.rows))])


def episodes(env, seeds, live):
    policy, rows = baseline_3gpp(), []
    for seed in seeds:
        t0 = time.monotonic()
        obs, info = env.reset(seed=seed)
        t1, r1 = time.monotonic(), getattr(env, "radio_t", 0.0)
        ho = steps = 0
        done = False
        while not done:
            obs, _, term, trunc, info = env.step(policy(obs, info))
            ho += info["handovers"]
            steps += 1
            done = term or trunc
        wall = time.monotonic() - t1
        row = dict(seed=seed, steps=steps, ho=ho, rlf=info["rlf"], stack_rlf=info.get("stack_rlf", False),
                   success=info["success"])
        if live:
            row.update(reset_s=round(t1 - t0, 2), step_wall_s=round(wall / steps, 3),
                       radio_per_wall=round((info["radio_time"] - r1) / wall, 3))
            print(row, flush=True)
        rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--label", required=True)
    ap.add_argument("--episodes", type=int, default=5)
    ap.add_argument("--out", default="results/testbed_speed")
    args = ap.parse_args()
    seeds = range(20_000, 20_000 + args.episodes)
    profile = subprocess.run(["powerprofilesctl", "get"], capture_output=True, text=True).stdout.strip()

    env, sampler = RLHandoverEnv(), Sampler()
    sampler.start()
    try:
        live = episodes(env, seeds, True)
    finally:
        sampler.stop.set()
        sampler.join()
        env.close()
    out = dict(label=args.label, sample_rate_hz=SAMPLE_RATE_HZ, power_profile=profile, live=live,
               radio_per_wall=round(float(np.mean([r["radio_per_wall"] for r in live])), 3),
               step_wall_s=round(float(np.mean([r["step_wall_s"] for r in live])), 3),
               reset_s=round(float(np.mean([r["reset_s"] for r in live])), 2),
               surrogate_ho=[r["ho"] for r in episodes(SurrogateHandoverEnv(), seeds, False)],
               **sampler.summary())
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, args.label + ".json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "live"}, indent=1))


if __name__ == "__main__":
    main()
