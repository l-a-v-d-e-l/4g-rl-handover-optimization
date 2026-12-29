"""Per-step CSV log with the same columns for the testbed and the surrogate."""
import csv
import os

from .config import TTT_MS

COLUMNS = ["episode", "step", "radio_time", "distance", "speed", "serving_cell",
           "rsrp_serving", "rsrp_target", "sinr_serving", "a3_db", "ttt_ms", "reconfigured",
           "throughput_mbps", "handovers", "ping_pongs", "rlf", "handover_failure", "route_end", "reward"]


class StepLogger:
    def __init__(self, path):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        new = not (os.path.exists(path) and os.path.getsize(path) > 0)
        self._f = open(path, "a", newline="")
        self._w = csv.writer(self._f)
        if new:
            self._w.writerow(COLUMNS)

    def log(self, episode, step, t, distance, speed, link, summary, action, reward):
        cell = summary.serving_cell
        self._w.writerow([
            episode, step, round(t, 3), round(distance, 2), round(speed, 2), cell,
            round(link.rsrp_dbm[cell], 2), round(max(r for i, r in enumerate(link.rsrp_dbm) if i != cell), 2),
            round(link.sinr_db[cell], 2),
            action[0], TTT_MS[action[1]], int(summary.reconfigured),
            round(summary.mean_throughput_mbps, 2), summary.handovers, summary.ping_pongs,
            int(summary.rlf), int(summary.handover_failure), int(summary.route_end), round(reward, 4),
        ])
        self._f.flush()

    def close(self):
        if not self._f.closed:
            self._f.close()
