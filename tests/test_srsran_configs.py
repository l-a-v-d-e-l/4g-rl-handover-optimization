"""configs/srsran/*.conf and handover/config.py must agree on the sample rate.

A mismatch raises no error: the broker's radio clock (samples / SAMPLE_RATE_HZ)
just runs at the wrong speed, and so do UE motion, L3 windows and step length.
"""
import re
import unittest
from pathlib import Path

from handover.config import SAMPLE_RATE_HZ

CONF = Path(__file__).resolve().parents[1] / "configs" / "srsran"
# srsRAN_4G phy_common.c srsran_symbol_sz(), default (non-standard) LTE rates
FFT_SIZE = {6: 128, 15: 256, 25: 384, 50: 768, 75: 1024, 100: 1536}


def value(name, key):
    m = re.search(rf"^[^#\n]*\b{key}\s*=\s*([0-9.e+]+)", (CONF / name).read_text(), re.M)
    return float(m.group(1))


class TestSrsranConfigs(unittest.TestCase):
    def test_base_srate_matches_radio_clock(self):
        for name in ("enb0.conf", "enb1.conf", "ue.conf"):
            self.assertEqual(value(name, "base_srate"), SAMPLE_RATE_HZ, name)

    def test_n_prb_matches_sample_rate(self):
        for name in ("enb0.conf", "enb1.conf"):
            self.assertEqual(FFT_SIZE[int(value(name, "n_prb"))] * 15e3, SAMPLE_RATE_HZ, name)

    def test_cell_search_rate_divides_base_rate(self):
        # rf_zmq_imp.c update_rates(): decimation must be an integer; srsUE searches at 1.92 MHz
        self.assertEqual(SAMPLE_RATE_HZ % 1.92e6, 0)


if __name__ == "__main__":
    unittest.main()
