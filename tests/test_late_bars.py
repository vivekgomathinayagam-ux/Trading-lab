"""Late-bar log (coach BOARD 2026-11-30 item 2): a bar that first appears with a time at or before the last bar
read is written to daytrade_late_bars_<day>.csv; trading is identical with and without late bars."""
import csv
import unittest
from datetime import timedelta

from tests.test_daytrade_runner import DAY, RunnerTests


class DropOneMD:
    """Like FakeMD, but bar `gap` is withheld until `release` minutes after it completed."""
    def __init__(self, base, gap, release):
        self.base, self.gap, self.release = base, gap, release

    def bars(self, sym, rng="1d", now=None):
        bars, px = self.base.bars(sym, rng, now)
        if rng == "1d":
            g = DAY + timedelta(minutes=self.gap)
            if now < g + timedelta(minutes=1 + self.release):
                bars = [b for b in bars if b.t != g]
        return bars, px


class LateBarTests(RunnerTests):
    def run_day(self, md, n=70):
        self.md = md
        r = self.runner()
        for i in range(1, n):
            r.step(DAY + timedelta(minutes=i, seconds=5))
        return r

    def test_late_bar_logged_once(self):
        base = self.md
        self.run_day(DropOneMD(base, gap=30, release=3))
        p = self.dir / f"daytrade_late_bars_{DAY.date().isoformat()}.csv"
        rows = list(csv.DictReader(p.open()))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["bar_start"], (DAY + timedelta(minutes=30)).isoformat())
        self.assertEqual(rows[0]["last_read"], (DAY + timedelta(minutes=32)).isoformat())

    def test_no_late_file_on_clean_day(self):
        self.run_day(self.md)
        self.assertFalse((self.dir / f"daytrade_late_bars_{DAY.date().isoformat()}.csv").exists())

    def test_trading_identical_with_logging(self):
        """Logging only: the clean day trades exactly as the existing runner test expects."""
        self.run_day(self.md)
        rows = list(csv.DictReader((self.dir / "daytrade_trades.csv").open()))
        self.assertEqual([r["reason"] for r in rows], ["target"])
        self.assertEqual([o.side for o in self.broker.orders], ["buy", "sell"])


del RunnerTests  # don't re-run the base tests from this module

if __name__ == "__main__":
    unittest.main()
