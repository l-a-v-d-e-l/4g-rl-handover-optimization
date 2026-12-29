"""Shared mobility bookkeeping: radio link monitoring (T310), handover
history with time-windowed ping-pong detection, and per-step accounting.

The broker feeds this from srsRAN log events and its radio clock; the
surrogate feeds it from its UE model. Both then produce identical
StepSummary objects for the reward function.
"""
from dataclasses import dataclass, field

from .channel import shannon_throughput_mbps
from .config import RadioLinkConfig, RewardConfig


class RadioLinkMonitor:
    """N310 = N311 = 1: start T310 when SINR < Qout, stop it when SINR > Qin."""

    def __init__(self, cfg: RadioLinkConfig):
        self.cfg = cfg
        self.t310_start = None
        self.failed = False

    def reset(self):
        self.t310_start = None
        self.failed = False

    def update(self, t, sinr_db):
        if self.failed:
            return True
        if sinr_db < self.cfg.q_out_db and self.t310_start is None:
            self.t310_start = t
        elif sinr_db > self.cfg.q_in_db:
            self.t310_start = None
        if self.t310_start is not None and t - self.t310_start >= self.cfg.t310_s:
            self.failed = True
        return self.failed

    def on_handover(self):
        # T310 is stopped on handover (TS 36.331 5.3.5.4).
        self.t310_start = None


@dataclass
class StepSummary:
    """Everything the reward and the logs need about one agent step."""
    mean_throughput_mbps: float = 0.0
    handovers: int = 0
    ping_pongs: int = 0
    reconfigured: bool = False
    rlf: bool = False
    route_end: bool = False
    handover_failure: bool = False
    serving_cell: int = 0

    def to_dict(self):
        return dict(self.__dict__)


@dataclass
class MobilityTracker:
    """Accumulates throughput and handover events between two agent decisions."""
    reward_cfg: RewardConfig
    serving_cell: int = 0
    last_ho_time: float = None
    last_ho_from: int = None
    _tput_sum: float = 0.0
    _tput_n: int = 0
    _hos: int = 0
    _pps: int = 0
    _interrupted_until: float = -1.0
    ho_times: list = field(default_factory=list)

    def reset(self, serving_cell=0):
        self.serving_cell = serving_cell
        self.last_ho_time = None
        self.last_ho_from = None
        self._interrupted_until = -1.0
        self.ho_times = []
        self._start_step()

    def _start_step(self):
        self._tput_sum = 0.0
        self._tput_n = 0
        self._hos = 0
        self._pps = 0

    def handover(self, t, target_cell, interruption_s=0.0):
        if target_cell == self.serving_cell:
            return False
        if (self.last_ho_from == target_cell and self.last_ho_time is not None
                and t - self.last_ho_time < self.reward_cfg.ping_pong_window_s):
            self._pps += 1
        self.last_ho_from = self.serving_cell
        self.last_ho_time = t
        self.serving_cell = target_cell
        self._hos += 1
        self.ho_times.append(t)
        self._interrupted_until = t + interruption_s
        return True

    def sample(self, t, sinr_db):
        tput = 0.0 if t < self._interrupted_until else shannon_throughput_mbps(sinr_db, self.reward_cfg)
        self._tput_sum += tput
        self._tput_n += 1

    def close_step(self, **flags) -> StepSummary:
        s = StepSummary(
            mean_throughput_mbps=self._tput_sum / self._tput_n if self._tput_n else 0.0,
            handovers=self._hos, ping_pongs=self._pps, serving_cell=self.serving_cell, **flags)
        self._start_step()
        return s


def compute_reward(s: StepSummary, cfg: RewardConfig) -> float:
    r = s.mean_throughput_mbps / cfg.throughput_cap_mbps
    r -= cfg.ho_cost * s.handovers
    r -= cfg.ping_pong_cost * s.ping_pongs
    if s.reconfigured:
        r -= cfg.reconfig_cost
    if s.rlf:
        r -= cfg.rlf_cost
    return float(r)
