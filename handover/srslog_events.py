"""Turn srsENB RRC log lines into ordered mobility events.

Which eNB *wrote* a line matters: "successfully handovered" is logged by the
**target** eNB (the Gaslighting bug of Phase 2 came from assuming the source).
"""
import re
from dataclasses import dataclass
from datetime import datetime

# Event kinds, in the order srsENB emits them during a handover.
SETUP = "setup"          # RRC connection established on this cell
REEST = "reest"          # RRC re-establishment completed on this cell (after RLF / HO failure)
HO_START = "ho_start"    # source cell starts S1 handover preparation
HO_IN = "ho_in"          # UE completed handover *into* this cell
REMOVED = "removed"      # UE context removed from this cell
RLC_FAIL = "rlc_fail"    # max RLC retx; also logged by the source after every HO
MEAS_REPORT = "meas_report"  # UE MeasurementReport received (A3 triggered)

_PATTERNS = (
    (HO_IN, re.compile(r"successfully handovered to cell_id")),
    (SETUP, re.compile(r"rrcConnectionSetupComplete")),
    (REEST, re.compile(r"rrcConnectionReestablishmentComplete")),
    (HO_START, re.compile(r"Starting S1 Handover")),
    (REMOVED, re.compile(r"Removed user rnti")),
    (RLC_FAIL, re.compile(r"Max RLC retx reached")),
    (MEAS_REPORT, re.compile(r"measurementReport")),
)
_TS = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d+)")
_RNTI = re.compile(r"rnti=0x([0-9a-fA-F]+)")


@dataclass(order=True)
class LogEvent:
    log_time: float     # srsRAN log timestamp (wall clock, seconds)
    cell: int
    kind: str
    rnti: int = -1      # -1 when the line carries no RNTI


def parse_line(line, cell):
    """Return a LogEvent for an interesting line, else None."""
    for kind, pat in _PATTERNS:
        if pat.search(line):
            m = _TS.match(line)
            ts = datetime.fromisoformat(m.group(1)).timestamp() if m else 0.0
            r = _RNTI.search(line)
            return LogEvent(ts, cell, kind, int(r.group(1), 16) if r else -1)
    return None


class ServingCellTracker:
    """Ground truth for "which cell is the UE on", derived only from events.

    Every (re)connection gets a fresh RNTI, and srsENB removes the *old*
    context some time later. A removal therefore only ends the connection if
    it is for the RNTI currently being served.
    """

    def __init__(self):
        self.serving_cell = None   # None = not connected (or unknown at startup)
        self.serving_rnti = -1
        self._last_cell = None     # survives a REMOVED that raced ahead of HO_IN

    def apply(self, ev: LogEvent):
        """Apply one event; returns the new serving cell if it changed by a
        handover (for ping-pong accounting), else None."""
        if ev.kind == HO_IN:
            prev = self.serving_cell if self.serving_cell is not None else self._last_cell
            self._connect(ev)
            return ev.cell if prev is not None and prev != ev.cell else None
        if ev.kind in (SETUP, REEST):
            self._connect(ev)
        elif (ev.kind == REMOVED and self.serving_cell == ev.cell
              and (ev.rnti == self.serving_rnti or ev.rnti < 0 or self.serving_rnti < 0)):
            self.serving_cell = None
        return None

    def _connect(self, ev):
        self.serving_cell = self._last_cell = ev.cell
        self.serving_rnti = ev.rnti
