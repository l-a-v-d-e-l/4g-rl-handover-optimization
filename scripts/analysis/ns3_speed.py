"""How fast is the 7-cell ns-3 LTE scenario? (decision D14, steps H3-H5)

  python3 scripts/analysis/ns3_speed.py single     # one process at a time, 3 repeats
  python3 scripts/analysis/ns3_speed.py parallel   # 1, 6, 12, 18 processes at once
  python3 scripts/analysis/ns3_speed.py check      # determinism, build profiles, effect of A3/TTT

Build first: ns3/build.sh opt && ns3/build.sh default
"""
import json
import os
import statistics as st
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(ROOT, "results", "ns3")
FADING = os.path.expanduser("~/ns-3/src/lte/model/fading-traces/fading_trace_EVA_60kmph.fad")
MAIN = dict(cells=7, prb=50, realRrc=1, fading=FADING, traffic=0)   # the >= 5x criterion applies to this
CONDITIONS = {
    "r": dict(cells=2, prb=25, realRrc=0, traffic=1),
    "s1": dict(cells=2, prb=50, realRrc=0, traffic=0),
    "s2": dict(cells=7, prb=50, realRrc=0, traffic=0),
    "s3": dict(cells=7, prb=50, realRrc=1, traffic=0),
    "main": MAIN,
    "main+traffic": dict(MAIN, traffic=1),
}


def available_mb():
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable"):
            return int(line.split()[1]) // 1024


def run(profile="opt", **args):
    cmd = [os.path.join(OUT, "bin", f"ho-speed-{profile}")] + [f"--{k}={v}" for k, v in args.items()]
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=OUT)
    if p.returncode:
        raise RuntimeError(f"{cmd}: exit {p.returncode}\n{p.stderr[-800:]}")
    return json.loads(p.stdout.strip().splitlines()[-1])


def single():
    rows = {}
    for name, c in CONDITIONS.items():
        r = [run(simTime=60, speed=11, seed=1, **c) for _ in range(3)]
        rows[name] = r
        print(f"{name:13s} median {st.median(x['x_real'] for x in r):6.1f} x real time  "
              f"(runs {', '.join('%.1f' % x['x_real'] for x in r)}; setup {r[0]['setup_s']:.2f} s, "
              f"events/sim-s {r[0]['events'] / 60:.0f}, HO {r[0]['ho']})", flush=True)
    return rows


def parallel():
    rows = {}
    for n in (1, 6, 12, 18):
        free = available_mb()
        if free - 150 * n < 2000:
            print(f"{n}: skipped, only {free} MB available")
            continue
        low = [free]
        with ThreadPoolExecutor(n + 1) as ex:
            t0 = time.monotonic()
            jobs = [ex.submit(run, simTime=100, speed=11, seed=s, **MAIN) for s in range(1, n + 1)]
            while not all(j.done() for j in jobs):
                low.append(available_mb())
                time.sleep(0.2)
            wall = time.monotonic() - t0
            r = [j.result() for j in jobs]
        rows[n] = dict(runs=r, wall=wall, mb_per_process=(free - min(low)) / n)
        print(f"{n:2d} processes: median {st.median(x['x_real'] for x in r):5.1f} x each, "
              f"sum {sum(x['x_real'] for x in r):6.1f} x, slowest {min(x['x_real'] for x in r):.1f} x, "
              f"~{rows[n]['mb_per_process']:.0f} MB each", flush=True)
    return rows


def check():
    keys = ("events", "ho", "ho_start", "ho_fail", "rlf", "reports")
    pick = lambda x: tuple(x[k] for k in keys)  # noqa: E731
    base = dict(MAIN, simTime=60, speed=27)
    with ThreadPoolExecutor(12) as ex:
        same = [ex.submit(run, seed=1, **base) for _ in range(2)]
        prof = [(ex.submit(run, "default", seed=s, **base), ex.submit(run, "opt", seed=s, **base)) for s in (2, 3)]
        lo = [ex.submit(run, seed=s, a3=0, ttt=0, **base) for s in range(1, 7)]
        hi = [ex.submit(run, seed=s, a3=8, ttt=640, **base) for s in range(1, 7)]
        a, b = (pick(j.result()) for j in same)
        print("same seed twice identical:", a == b, a)
        for d, o in prof:
            print("default == opt:", pick(d.result()) == pick(o.result()), pick(d.result()), pick(o.result()))
        out = {}
        for name, js in (("0 dB / 0 ms", lo), ("8 dB / 640 ms", hi)):
            r = out[name] = [j.result() for j in js]
            print(f"{name:14s} HO {[x['ho'] for x in r]} HO fail {[x['ho_fail'] for x in r]} RLF {[x['rlf'] for x in r]}")
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    result = {"single": single, "parallel": parallel, "check": check}[mode]()
    json.dump(result, open(os.path.join(OUT, f"speed_{mode}.json"), "w"), indent=1)
