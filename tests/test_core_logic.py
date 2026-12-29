"""Unit tests for the logic shared by the testbed and the surrogate.
Run: python3 -m unittest discover tests
"""
import math
import unittest

import numpy as np

from handover.channel import Channel
from handover.config import SAMPLE_RATE_HZ, ChannelConfig, RadioLinkConfig, RewardConfig
from handover.mobility import MobilityTracker, RadioLinkMonitor, StepSummary, compute_reward
from handover.srslog_events import HO_IN, REMOVED, SETUP, LogEvent, ServingCellTracker, parse_line

SAMPLES_PER_MS = round(SAMPLE_RATE_HZ / 1000)

# Real lines from logs/enb{0,1}.log (2026-10-11 sanity run).
L_SETUP0 = "2026-10-11T20:17:56.958714 [RRC    ] [I] Rx SRB1 PDU, rnti=0x46 - rrcConnectionSetupComplete (20 B)"
L_HO_IN1 = "2026-10-11T20:19:18.270215 [RRC    ] [I] User rnti=0x46 successfully handovered to cell_id=0x2"
L_REMOVED0 = "2026-10-11T20:19:18.300000 [RRC    ] [I] Removed user rnti=0x46"
L_RECONF = "2026-10-11T20:18:29.047686 [RRC    ] [I] Rx SRB1 PDU, rnti=0x46 - rrcConnectionReconfigurationComplete (2 B)"


class TestLogEvents(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse_line(L_SETUP0, 0).kind, SETUP)
        ev = parse_line(L_HO_IN1, 1)
        self.assertEqual((ev.kind, ev.cell), (HO_IN, 1))
        # ReconfigurationComplete also follows every agent reconfiguration and
        # every handover, so it must not be read as "connected".
        self.assertIsNone(parse_line(L_RECONF, 0))

    def test_handover_is_attributed_to_target_cell(self):
        t = ServingCellTracker()
        t.apply(parse_line(L_SETUP0, 0))
        self.assertEqual(t.apply(parse_line(L_HO_IN1, 1)), 1)
        t.apply(parse_line(L_REMOVED0, 0))   # source releases the context afterwards
        self.assertEqual(t.serving_cell, 1)

    def test_removed_racing_ahead_of_ho_in_still_counts_handover(self):
        t = ServingCellTracker()
        t.apply(LogEvent(0.0, 0, SETUP))
        t.apply(LogEvent(2.0, 0, REMOVED))
        self.assertIsNone(t.serving_cell)
        self.assertEqual(t.apply(LogEvent(1.9, 1, HO_IN)), 1)

    def test_reestablishment_reconnects_and_old_rnti_removal_is_ignored(self):
        # 2026-10-14 live run: HO failure -> re-establishment on cell 0 with a
        # new RNTI; the old RNTI's removal arrives afterwards.
        t = ServingCellTracker()
        t.apply(parse_line("2026-10-14T18:54:30.0 [RRC    ] [I] Rx SRB1 PDU, rnti=0x4c - rrcConnectionSetupComplete (20 B)", 0))
        t.apply(parse_line("2026-10-14T18:54:55.228133 [RRC    ] [I] Rx SRB1 PDU, rnti=0x4d - rrcConnectionReestablishmentComplete (2 B)", 0))
        t.apply(parse_line("2026-10-14T18:54:56.0 [RRC    ] [I] Removed user rnti=0x4c", 0))
        self.assertEqual((t.serving_cell, t.serving_rnti), (0, 0x4d))
        t.apply(parse_line("2026-10-14T18:55:00.0 [RRC    ] [I] Removed user rnti=0x4d", 0))
        self.assertIsNone(t.serving_cell)

    def test_double_handover_in_one_step_keeps_order(self):
        # Old env: ho0 and ho1 both > 0 in one step -> "cell 1 if ho1 >= ho0",
        # which is wrong for 0->1->0. Events are now applied by timestamp.
        t = ServingCellTracker()
        t.apply(LogEvent(0.0, 0, SETUP))
        for ev in sorted([LogEvent(1.3, 0, HO_IN), LogEvent(1.0, 1, HO_IN)]):
            t.apply(ev)
        self.assertEqual(t.serving_cell, 0)


class TestMobility(unittest.TestCase):
    def test_ping_pong_window(self):
        m = MobilityTracker(RewardConfig(ping_pong_window_s=1.0))
        m.reset(0)
        m.handover(10.0, 1)
        m.handover(10.6, 0)      # back within 1 s -> ping-pong
        m.handover(12.0, 1)      # 1.4 s later -> not a ping-pong
        s = m.close_step()
        self.assertEqual((s.handovers, s.ping_pongs, s.serving_cell), (3, 1, 1))

    def test_interruption_zeroes_throughput(self):
        m = MobilityTracker(RewardConfig())
        m.reset(0)
        m.handover(0.0, 1, interruption_s=0.05)
        for k in range(10):
            m.sample(0.01 * k, 30.0)   # capped at 100 Mbps
        self.assertAlmostEqual(m.close_step().mean_throughput_mbps, 0.5 * 100.0)

    def test_t310(self):
        rlm = RadioLinkMonitor(RadioLinkConfig(q_out_db=-8, q_in_db=-6, t310_s=1.0))
        self.assertFalse(rlm.update(0.0, -9))
        self.assertFalse(rlm.update(0.5, -7))     # between Qout and Qin: T310 keeps running
        self.assertTrue(rlm.update(1.0, -9))
        rlm.reset()
        rlm.update(0.0, -9)
        rlm.update(0.5, -5)                       # back in sync: T310 stopped
        self.assertFalse(rlm.update(1.2, -9))

    def test_reward_terms(self):
        cfg = RewardConfig()
        s = StepSummary(mean_throughput_mbps=50, handovers=1, ping_pongs=1, reconfigured=True, rlf=True)
        expected = 0.5 - cfg.ho_cost - cfg.ping_pong_cost - cfg.reconfig_cost - cfg.rlf_cost
        self.assertAlmostEqual(compute_reward(s, cfg), expected)


class TestBrokerIQ(unittest.TestCase):
    def test_gains_keep_iq_blocks_complex64(self):
        # np.float64 gains promoted complex64 blocks to complex128 (2x bytes)
        # and stalled the live testbed right after every reset.
        from handover.broker_core import BrokerCore
        core = BrokerCore()
        iq = np.ones(SAMPLES_PER_MS, np.complex64)
        for seed in range(20):
            core.handle({"cmd": "reset", "seed": seed})
            g0, g1 = core.gains
            self.assertIs(type(g0), float)
            self.assertIs(type(g1), float)
            self.assertEqual(((iq * g0) + (iq * g1)).nbytes, iq.nbytes)


class TestStreamAligner(unittest.TestCase):
    def test_enb0_block_length_is_kept_and_enb1_is_buffered(self):
        from handover.broker_core import StreamAligner
        al = StreamAligner()
        a = lambda n, v: np.full(n, v, np.complex64)  # noqa: E731
        out = al.align(a(3, 0), a(1, 1))           # eNB1 short: pad, keep length 3
        self.assertEqual(len(out), 3)
        out = al.align(a(1, 0), a(3, 2))           # eNB1 long: keep the rest for later
        self.assertEqual(out.tolist(), [2])
        self.assertEqual(al.align(a(2, 0), a(0, 0)).tolist(), [2, 2])


class TestDlNoise(unittest.TestCase):
    def test_mix_dl_keeps_size_and_noise_level(self):
        from handover.broker_core import mix_dl
        rng = np.random.default_rng(0)
        iq0 = (np.ones(SAMPLES_PER_MS) * (1 + 1j)).astype(np.complex64)
        iq1 = np.zeros(SAMPLES_PER_MS, np.complex64)
        out = mix_dl(iq0, iq1, np.float64(0.5), np.float64(0.0), np.float64(1e-3), rng)
        self.assertEqual(out.dtype, np.complex64)
        self.assertEqual(out.nbytes, iq0.nbytes)
        noise = out - iq0 * 0.5
        self.assertAlmostEqual(np.mean(np.abs(noise) ** 2) / 2.0, 1e-3, delta=1e-4)

    def test_noise_tracks_strongest_cell(self):
        import handover.broker_core as bc
        from handover.broker_core import BrokerCore
        UE_SINR_CEILING_DB = 30.0
        old, bc.UE_SINR_CEILING_DB = bc.UE_SINR_CEILING_DB, UE_SINR_CEILING_DB
        self.addCleanup(setattr, bc, "UE_SINR_CEILING_DB", old)
        core = BrokerCore()
        core.handle({"cmd": "reset", "seed": 3})
        for d in (0.0, 250.0, 500.0):
            core.distance = d
            core._update_link()
            self.assertAlmostEqual(core.dl_noise_rel / max(core.gains) ** 2, 10 ** (-UE_SINR_CEILING_DB / 10))


class TestChannel(unittest.TestCase):
    def test_noise_is_per_resource_element(self):
        # RSRP is per 15 kHz RE; the 20 MHz noise floor (-101 dBm) made the
        # cell edge artificially noise limited.
        self.assertAlmostEqual(ChannelConfig().noise_per_re_dbm, -123.2, places=1)

    def test_uma_levels(self):
        ch = Channel()
        ch._shadow[:] = 0.0
        self.assertAlmostEqual(ch.state(250.0).rsrp_dbm[0], 15.17 - (15.3 + 37.6 * math.log10(250)), places=1)
        st = ch.state(250.0)
        self.assertAlmostEqual(st.sinr_db[0], 0.0, places=2)

    def test_channel_depends_only_on_seed_and_position(self):
        a, b = Channel(), Channel()
        a.new_episode(np.random.default_rng(7))
        b.new_episode(np.random.default_rng(7))
        for d in (0.0, 123.4, 250.0, 499.9):
            self.assertEqual(a.state(d).rsrp_dbm, b.state(d).rsrp_dbm)


if __name__ == "__main__":
    unittest.main()
