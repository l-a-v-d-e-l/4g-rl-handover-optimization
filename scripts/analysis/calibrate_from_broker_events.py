"""Measure srsRAN handover timing in *radio* time from logs/broker_events.csv
(written by the broker) and compare with the surrogate's UEConfig.

  python3 scripts/analysis/calibrate_from_broker_events.py

MeasurementReport -> "Starting S1 Handover" -> "successfully handovered" are
matched in order; the report-to-completion delay is what UEConfig.ho_prep_s
models.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import csv  # noqa: E402

import numpy as np  # noqa: E402

from handover.config import UEConfig  # noqa: E402
from handover.paths import LOG_DIR  # noqa: E402


def main():
    path = LOG_DIR / "broker_events.csv"
    rows = [dict(radio=float(r[0]), wall=float(r[1]), cell=int(r[2]), kind=r[3], dist=float(r[4]))
            for r in csv.reader(open(path))]
    rows.sort(key=lambda r: r["wall"])
    delays, prep, wall_delays = [], [], []
    report = start = None
    for r in rows:
        if r["kind"] == "meas_report" and report is None:
            report = r
        elif r["kind"] == "ho_start" and report is not None:
            start = r
        elif r["kind"] == "ho_in" and report is not None:
            delays.append(r["radio"] - report["radio"])
            wall_delays.append(r["wall"] - report["wall"])
            if start is not None:
                prep.append(r["radio"] - start["radio"])
            report = start = None
    if not delays:
        print(f"no complete MeasurementReport -> handover sequences in {path}")
        return
    q = lambda x: np.percentile(x, [10, 50, 90])  # noqa: E731
    print(f"{len(delays)} handovers")
    print("report -> HO complete, radio s (p10/p50/p90):", np.round(q(delays), 3))
    print("report -> HO complete, wall  s (p10/p50/p90):", np.round(q(wall_delays), 3))
    if prep:
        print("S1 start -> HO complete, radio s:", np.round(q(prep), 3))
    print(f"surrogate UEConfig.ho_prep_s = {UEConfig().ho_prep_s} s  -> set it to the radio p50 above")


if __name__ == "__main__":
    main()
