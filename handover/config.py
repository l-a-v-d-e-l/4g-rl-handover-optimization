"""Single source of truth for the scenario, the radio model, the action set
and the reward. The srsRAN environment (env.py + broker.py) and the
surrogate (surrogate.py) both read these, so they cannot drift apart.

Units: RSRP is per resource element (dBm/15 kHz), as measured by an LTE UE.
SINR therefore has to use the per-RE noise floor, not the 20 MHz one.
"""
import math
from dataclasses import dataclass, field

# --- Action set (TS 36.331 ReportConfigEUTRA) ------------------------------
# TimeToTrigger enum index -> milliseconds.
TTT_MS = (0, 40, 64, 80, 100, 128, 160, 256, 320, 480, 512, 640, 1024, 1280, 2560, 5120)
N_A3 = 16          # A3 offset index i -> i dB (sent to srsENB as 2*i, ASN.1 unit 0.5 dB)
N_TTT = len(TTT_MS)

# Reference 3GPP-style fixed configuration used by every baseline/sanity check.
BASELINE_A3_DB = 3
BASELINE_TTT_MS = 320
BASELINE_ACTION = (BASELINE_A3_DB, TTT_MS.index(BASELINE_TTT_MS))

# --- Timing ----------------------------------------------------------------
STEP_S = 0.5            # one agent decision period, in *radio* time
# srsUE keeps a neighbour measurement for 5 s after its last update
# (rrc_cell.h neighbour_timeout_ms). After a reset the previous serving cell
# lingers as a "neighbour" with its old, high RSRP and can fire a bogus A3
# report; the testbed waits this long on cell 0 before the UE starts moving.
UE_SETTLE_S = 6.0
TICK_S = 0.01           # physics / UE-model resolution
SAMPLE_RATE_HZ = 11.52e6  # srsRAN base_srate for 50 PRB (768-point FFT x 15 kHz); must match configs/srsran/*.conf


@dataclass
class ChannelConfig:
    """Sites and the road the UE follows. Default: two sites, straight road
    from site 0 to site 1 (the live testbed scenario).

    Path loss follows 3GPP TR 36.814 UMa: PL = 128.1 + 37.6 log10(d_km),
    46 dBm over 1200 REs, sigma = 8 dB, decorrelation distance 50 m.
    """
    sites: tuple = ((0.0, 0.0), (500.0, 0.0))     # (x, y) in metres; index = cell id
    route: tuple = ((0.0, 0.0), (500.0, 0.0))     # polyline waypoints the UE drives along
    tx_power_per_re_dbm: float = 46.0 - 10 * math.log10(1200)
    pl_intercept_db: float = 128.1 - 37.6 * 3   # so PL(d_m) = intercept + slope*log10(d_m)
    pl_slope_db: float = 37.6
    min_distance_m: float = 10.0
    shadow_sigma_db: float = 8.0
    shadow_decorr_m: float = 50.0
    noise_figure_db: float = 9.0
    rsrp_max_dbm: float = -44.0            # also the 0 dBFS reference for broker gains
    rsrp_min_dbm: float = -140.0

    @property
    def n_cells(self) -> int:
        return len(self.sites)

    @property
    def route_m(self) -> float:
        return sum(math.dist(a, b) for a, b in zip(self.route[:-1], self.route[1:]))

    @property
    def noise_per_re_dbm(self) -> float:
        return -174.0 + 10 * math.log10(15e3) + self.noise_figure_db


@dataclass
class MotionConfig:
    """How fast the UE moves along the route.

    constant: one speed per episode, uniform in [speed_min, speed_max].
    variable: a random sequence of segments (stop / pedestrian / urban / fast)
    with bounded acceleration, redrawn every episode.
    """
    kind: str = "constant"
    speed_min_mps: float = 10.0      # also the observation normalisation range
    speed_max_mps: float = 33.0
    # variable profile: (name, probability, (v_lo, v_hi), (dur_lo_s, dur_hi_s))
    segments: tuple = (
        ("stop", 0.15, (0.0, 0.0), (2.0, 8.0)),
        ("pedestrian", 0.15, (1.0, 2.0), (5.0, 15.0)),
        ("urban", 0.40, (8.0, 14.0), (5.0, 20.0)),
        ("fast", 0.30, (20.0, 33.0), (5.0, 20.0)),
    )
    accel_mps2: float = 2.5
    decel_mps2: float = 4.0


@dataclass
class UEConfig:
    """srsUE-like measurement / mobility behaviour (used by the surrogate only;
    in the testbed the real srsUE/srsENB provide it)."""
    meas_period_s: float = 0.2      # srsue phy.intra_freq_meas_period_ms default
    l3_filter_k: int = 4            # rr*.conf rsrp_config -> a = 0.5^(k/4)
    hysteresis_db: float = 0.0      # rr*.conf hysteresis
    reconfig_delay_s: float = 0.02  # UDP -> RRCConnectionReconfiguration applied in UE
    ho_prep_s: float = 0.063        # MeasurementReport -> HO complete; measured on the testbed 2026-10-14 (7 HOs, p10-p90 59-64 ms radio time)
    ho_interruption_s: float = 0.05  # user-plane interruption during execution

    @property
    def l3_alpha(self) -> float:
        return 0.5 ** (self.l3_filter_k / 4.0)


@dataclass
class RadioLinkConfig:
    """TS 36.133 / 36.331 radio link monitoring on the serving-cell SINR."""
    q_out_db: float = -8.0
    q_in_db: float = -6.0
    t310_s: float = 1.0


@dataclass
class RewardConfig:
    throughput_cap_mbps: float = 100.0
    bandwidth_mhz: float = 20.0
    shannon_efficiency: float = 0.6
    ho_cost: float = 1.0            # signalling + interruption per handover
    ping_pong_cost: float = 5.0     # extra, when returning to the previous cell
    ping_pong_window_s: float = 1.0  # minimum time of stay (TR 36.839)
    reconfig_cost: float = 0.1      # per RRC reconfiguration triggered by the agent
    rlf_cost: float = 50.0


@dataclass
class ScenarioConfig:
    channel: ChannelConfig = field(default_factory=ChannelConfig)
    motion: MotionConfig = field(default_factory=MotionConfig)
    ue: UEConfig = field(default_factory=UEConfig)
    rlm: RadioLinkConfig = field(default_factory=RadioLinkConfig)
    reward: RewardConfig = field(default_factory=RewardConfig)
    include_position: bool = True   # ablation: hide distance from the agent
    max_steps: int = 1000
