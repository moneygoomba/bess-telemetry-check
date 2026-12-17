import unittest

from telemetry import check


class TestTelemetry(unittest.TestCase):
    def test_sorts_each_asset_and_flags_gap_and_alarm(self):
        rows = [
            dict(asset="PCS-01", seconds="60", alarm="DC_LINK_WARN"),
            dict(asset="PCS-02", seconds="0", alarm=""),
            dict(asset="PCS-01", seconds="10", alarm=""),
            dict(asset="PCS-02", seconds="30", alarm=""),
        ]
        self.assertEqual(check(rows), [
            "PCS-01: heartbeat gap 10s to 60s",
            "PCS-01: alarm DC_LINK_WARN at 60s",
        ])

    def test_duplicate_is_rejected(self):
        row = dict(asset="A", seconds="10", alarm="")
        with self.assertRaises(ValueError):
            check([row, row])

    def test_nan_is_rejected(self):
        with self.assertRaises(ValueError):
            check([dict(asset="A", seconds="nan", alarm="")])
