"""YahooBars: off-minute placeholder rows are dropped (LESSONS 60); whole-minute bars are unchanged."""
import unittest
from datetime import datetime, timezone
from unittest import mock

from engine.marketdata import YahooBars

T0 = int(datetime(2026, 11, 25, 15, 0, tzinfo=timezone.utc).timestamp())   # 10:00 ET


def payload(rows):
    ts = [r[0] for r in rows]
    q = {k: [r[i + 1] for r in rows] for i, k in enumerate(("open", "high", "low", "close", "volume"))}
    return {"chart": {"result": [{"meta": {"regularMarketPrice": 100.0}, "timestamp": ts,
                                  "indicators": {"quote": [q]}}]}}


class FakeResp:
    def __init__(self, js):
        self.js = js

    def raise_for_status(self):
        pass

    def json(self):
        return self.js


class OffMinute(unittest.TestCase):
    def fetch(self, rows, now):
        md = YahooBars()
        with mock.patch.object(md.s, "get", return_value=FakeResp(payload(rows))):
            return md.bars("SPY", now=now)[0]

    def test_placeholder_row_dropped(self):
        rows = [(T0, 100, 101, 99, 100.5, 1000),
                (T0 + 116, 100.4, 100.4, 100.4, 100.4, 0)]          # 10:01:56 flat row
        now = datetime.fromtimestamp(T0 + 200, timezone.utc)
        bars = self.fetch(rows, now)
        self.assertEqual([b.t.strftime("%H:%M:%S") for b in bars], ["10:00:00"])

    def test_real_bar_after_placeholder_is_newer_than_last(self):
        # poll 1 sees the placeholder only; poll 2 sees the real 10:01 bar: it must not be older than anything kept
        now = datetime.fromtimestamp(T0 + 200, timezone.utc)
        first = self.fetch([(T0, 100, 101, 99, 100.5, 1000), (T0 + 116, 100.4, 100.4, 100.4, 100.4, 0)], now)
        second = self.fetch([(T0, 100, 101, 99, 100.5, 1000), (T0 + 60, 100.5, 100.9, 100.2, 100.6, 800)], now)
        last = max(b.t for b in first)
        self.assertTrue(any(b.t > last for b in second))

    def test_whole_minute_bars_unchanged(self):
        rows = [(T0 + 60 * i, 100 + i, 101 + i, 99 + i, 100.5 + i, 1000 + i) for i in range(5)]
        now = datetime.fromtimestamp(T0 + 600, timezone.utc)
        bars = self.fetch(rows, now)
        self.assertEqual(len(bars), 5)
        self.assertEqual([(b.o, b.c, b.v) for b in bars], [(100 + i, 100.5 + i, 1000 + i) for i in range(5)])


if __name__ == "__main__":
    unittest.main()
