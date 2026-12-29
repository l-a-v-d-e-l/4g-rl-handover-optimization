"""Pure-Python stand-in for the srsRAN testbed (fast pre-training, benchmarks).

It shares the channel, the radio link monitor, the step accounting, the
reward and the observation with the real environment (handover/env.py), and
replaces srsUE/srsENB with a small model of their mobility behaviour:

* neighbour/serving measurement every `meas_period_s`, L3 filter a = 0.5^(k/4)
* Event A3 entering condition  Mn - Ms > off + hys, Time-To-Trigger counted in
  `TICK_S` resolution, re-armed after every report/handover
* a reconfiguration (new A3/TTT) reaches the UE after `reconfig_delay_s` and
  clears the TTT timer, as srsUE does (rrc_meas.cc: remove_varmeas_report ->
  trigger_state.erase, TS 36.331 5.5.2.6); it is deferred while a handover runs
* handover executes `ho_prep_s` after the report; it fails if the target SINR
  is below Qout at that moment (too-early / wrong-cell)

Calibrate the UE timings against the testbed with
`scripts/analysis/calibrate_from_broker_events.py`.
"""
import gymnasium as gym
import numpy as np
from gymnasium import spaces

from .channel import Channel
from .config import BASELINE_A3_DB, N_A3, N_TTT, STEP_S, TICK_S, TTT_MS, ScenarioConfig
from .motion import Motion
from .mobility import MobilityTracker, RadioLinkMonitor, compute_reward
from .observation import ObservationBuilder, observation_space
from .steplog import StepLogger

# What srsENB starts with (configs/srsran/rr*.conf: a3_offset = 6 -> 3 dB, TTT 480 ms).
DEFAULT_ACTION = (BASELINE_A3_DB, TTT_MS.index(480))


class SurrogateHandoverEnv(gym.Env):
    metadata = {"render_modes": []}

    def __init__(self, cfg: ScenarioConfig = None, log_file=None, fixed_speed=None):
        super().__init__()
        self.cfg = cfg or ScenarioConfig()
        self.observation_space = observation_space()
        self.action_space = spaces.MultiDiscrete([N_A3, N_TTT])
        self.channel = Channel(self.cfg.channel)
        self.motion = Motion(self.cfg.motion)
        self.tracker = MobilityTracker(self.cfg.reward)
        self.rlm = RadioLinkMonitor(self.cfg.rlm)
        self.obs_builder = ObservationBuilder(self.cfg)
        self.logger = StepLogger(log_file) if log_file else None
        self.fixed_speed = fixed_speed
        self.route_m = self.channel.route.length
        self.episode = 0

    # --- gym API -----------------------------------------------------------
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.episode += 1
        self.step_count = 0
        speed = (options or {}).get("speed", self.fixed_speed)
        # Motion first: the original scenario drew its speed before the shadowing.
        self.motion.new_episode(self.np_random, speed)
        self.channel.new_episode(self.np_random)
        self.t = 0.0
        self.d = 0.0
        self.link = self.channel.state(self.d)
        self.tracker.reset(0)
        self.rlm.reset()
        self.obs_builder.reset()
        self.active = DEFAULT_ACTION
        self.requested = DEFAULT_ACTION
        self._pending = None            # (apply_time, action)
        self._filtered = list(self.link.rsrp_dbm)
        self._next_meas = self.cfg.ue.meas_period_s
        self._t_enter = {}              # neighbour -> time its A3 entering condition began
        self._ho_at = None
        self._ho_target = None
        return self._obs(), {"speed": self.motion.speed_mps}

    def step(self, action):
        self.step_count += 1
        action = (int(action[0]), int(action[1]))
        reconfigured = action != self.requested
        if reconfigured:
            self.requested = action
            self._pending = (self.t + self.cfg.ue.reconfig_delay_s, action)

        rlf = ho_fail = False
        t_end = self.t + STEP_S
        while self.t < t_end - 1e-9:
            self.t += TICK_S
            self.d = self.motion.advance(self.d, TICK_S, self.route_m)
            self.link = self.channel.state(self.d)
            if not self._ue_tick():
                rlf = ho_fail = True
                break
            serving = self.tracker.serving_cell
            sinr = self.link.sinr_db[serving]
            self.tracker.sample(self.t, sinr)
            if self.rlm.update(self.t, sinr):
                rlf = True
                break
            if self.d >= self.route_m:
                break

        route_end = self.d >= self.route_m
        summary = self.tracker.close_step(reconfigured=reconfigured, rlf=rlf,
                                          route_end=route_end, handover_failure=ho_fail)
        reward = compute_reward(summary, self.cfg.reward)
        terminated = rlf or route_end
        truncated = not terminated and self.step_count >= self.cfg.max_steps
        obs = self._obs()
        info = self._info(summary)
        if self.logger:
            self.logger.log(self.episode, self.step_count, self.t, self.d, self.motion.speed_mps,
                            self.link, summary, action, reward)
        return obs, reward, terminated, truncated, info

    def close(self):
        if self.logger:
            self.logger.close()

    # --- UE model ----------------------------------------------------------
    def _ue_tick(self):
        """Advance the srsUE/srsENB mobility model by one tick.
        Returns False on handover failure."""
        ue = self.cfg.ue
        serving = self.tracker.serving_cell

        if self._pending and self.t >= self._pending[0] - 1e-9 and self._ho_at is None:
            self.active = self._pending[1]
            self._pending = None
            self._t_enter.clear()         # reportConfig modified -> TTT restarts

        if self.t >= self._next_meas - 1e-9:
            self._next_meas += ue.meas_period_s
            a = ue.l3_alpha
            self._filtered = [(1 - a) * f + a * r for f, r in zip(self._filtered, self.link.rsrp_dbm)]
            a3_db = self.active[0]
            # srsUE keeps one A3 trigger state per neighbour PCI.
            for n in range(self.channel.n_cells):
                if n == serving:
                    continue
                if not (self._filtered[n] - self._filtered[serving] > a3_db + ue.hysteresis_db):
                    self._t_enter.pop(n, None)
                elif n not in self._t_enter:
                    self._t_enter[n] = self.t

        if self._ho_at is None and self._t_enter:
            ttt_s = TTT_MS[self.active[1]] / 1000.0 - 1e-9
            ready = [n for n, t0 in self._t_enter.items() if self.t - t0 >= ttt_s]
            if ready:
                # The source eNB hands over to the strongest reported cell.
                self._ho_target = max(ready, key=lambda n: self._filtered[n])
                self._ho_at = self.t + ue.ho_prep_s

        if self._ho_at is not None and self.t >= self._ho_at - 1e-9:
            self._ho_at = None
            self._t_enter.clear()
            target = self._ho_target
            if self.link.sinr_db[target] < self.cfg.rlm.q_out_db:
                return False
            self.tracker.handover(self.t, target, ue.ho_interruption_s)
            self.rlm.on_handover()
        return True

    # --- helpers -----------------------------------------------------------
    def _time_since_ho(self):
        last = self.tracker.last_ho_time
        return self.t - (last if last is not None else 0.0)

    def _obs(self):
        return self.obs_builder.build(self.link.rsrp_dbm, self.link.sinr_db, self.tracker.serving_cell,
                                      self.motion.speed_mps, self.d, self.requested, self._time_since_ho())

    def _info(self, summary):
        info = summary.to_dict()
        info.update(distance=self.d, speed=self.motion.speed_mps, radio_time=self.t,
                    success=summary.route_end and not summary.rlf, segment=self.motion.segment)
        return info
