"""Batch 10 (H34 gap-day first hour, H34b gap filter, H35 ties, H36 Flux alignment): no look-ahead and cases."""
import unittest

import numpy as np
import pandas as pd

from lab.foundry import batch10 as b10
from lab.foundry.rules import COST
from lab.tests.test_foundry_batch8 import perturb_after, random_sess, sess


class NoLookAhead(unittest.TestCase):
    def test_h34_decision_ignores_bars_after_1030(self):
        for seed in range(60):
            s = random_sess(seed)
            s["pc"] = s["o"][0] / (1.008 if seed % 2 else 0.992)
            t = perturb_after(s, b10.SIG_M // 5 + 2, seed)      # change every bar after the 10:30 fill bar
            a = [(x["cell"], x["side"], round(x["stop_pct"], 10)) for x in b10.h34_session(s, "X")]
            b = [(x["cell"], x["side"], round(x["stop_pct"], 10)) for x in b10.h34_session(t, "X")]
            self.assertEqual(a, b)


class Cases(unittest.TestCase):
    def test_gap_up_with_trade_stops_at_first_hour_low(self):
        closes = [101.0, 100.6, 100.7, 100.9, 101.0, 101.1, 101.2, 101.8, 101.3, 101.4, 101.5, 101.6] + [102.0] * 66
        s = sess(closes, pc=100.0, wick=0.0)
        tr = {x["cell"]: x for x in b10.h34_session(s, "X")}
        self.assertIn("with_G0.6", tr)
        self.assertIn("fade_G0.3", tr)
        w = tr["with_G0.3"]
        self.assertEqual(w["side"], 1)
        self.assertGreater(w["gross"], 0)
        self.assertAlmostEqual(w["gross"] - w["net"], COST)
        self.assertEqual(tr["fade_G0.3"]["why"], "stop")

    def test_small_gap_no_trade(self):
        s = sess([100.1] * 78, pc=100.0, wick=0.0)
        self.assertEqual(b10.h34_session(s, "X"), [])

    def test_against_gap_mask(self):
        t = pd.to_datetime(["2024-01-02 09:50", "2024-01-02 10:40", "2024-01-02 09:50", "2024-01-02 09:50"]).tz_localize("America/New_York")
        sig = pd.DataFrame({"sym": ["SPY", "SPY", "SPXU", "TQQQ"], "day": ["2024-01-02"] * 4, "t": t})
        gaps = {("SPY", "2024-01-02"): -0.005, ("QQQ", "2024-01-02"): 0.001}
        self.assertEqual(list(b10.against_gap(sig, gaps)), [True, False, False, False])

    def test_tie_alternatives(self):
        g = pd.DataFrame({"sym": ["QQQ", "TQQQ"], "pnl": [0.1, 0.3]})
        self.assertEqual(b10.tie_alt(g, "long3x").sym, "TQQQ")
        self.assertIsNone(b10.tie_alt(g, "spxu"))
        g2 = pd.DataFrame({"sym": ["SQQQ", "SPXU"], "pnl": [0.1, 0.3]})
        self.assertEqual(b10.tie_alt(g2, "spxu").sym, "SPXU")
        self.assertIsNone(b10.tie_alt(g2, "long3x"))

    def test_paired_fills_missing_sessions_with_zero(self):
        a = pd.DataFrame({"day": ["d1", "d2"], "pnl": [1.0, -1.0]})
        b = pd.DataFrame({"day": ["d1"], "pnl": [1.0]})
        p = b10.paired(a, b)
        self.assertEqual(list((p.alt - p.base).values), [0.0, 1.0])

    def test_flux_alignment_picks_shift(self):
        idx = pd.date_range("2026-11-16 09:30", periods=60, freq="min", tz="America/New_York")
        bars = pd.DataFrame({"o": np.linspace(100, 106, 60), "c": np.linspace(100.05, 106.05, 60)}, index=idx)
        bars["h"], bars["l"] = bars.c + 0.05, bars.o - 0.05
        f = pd.DataFrame({"price": bars.c.shift(1).values, "xl": 99.0, "xu": 102.0}, index=idx).dropna()
        k, g = b10.align_flux(f, bars)
        self.assertEqual(k, 1)
        self.assertTrue(np.allclose(g.price.values, bars.c.reindex(g.index).values))
        f0 = pd.DataFrame({"price": bars.c.values, "xl": 99.0, "xu": 102.0}, index=idx)
        self.assertEqual(b10.align_flux(f0, bars)[0], 0)


if __name__ == "__main__":
    unittest.main()


class LoaderOffMinute(unittest.TestCase):
    def test_off_minute_rows_dropped(self):
        import tempfile, os
        from lab.foundry.rules import load_bars
        rows = "t,o,h,l,c,v\n2026-12-02T10:00:00-05:00,1,2,0.5,1.5,100\n2026-12-02T10:00:41-05:00,1.4,1.4,1.4,1.4,0\n" \
               "2026-12-02T10:01:00-05:00,1.5,1.6,1.4,1.55,90\n"
        fd, p = tempfile.mkstemp(suffix=".csv")
        os.write(fd, rows.encode()); os.close(fd)
        d = load_bars(p)
        self.assertEqual(len(d), 2)
        self.assertEqual(list(d.c), [1.5, 1.55])


class NewsFetch(unittest.TestCase):
    def test_months_and_paging(self):
        from datetime import date
        from lab.news import fetch_news as fn
        self.assertEqual([a.isoformat() for a, _ in fn.months(date(2026, 11, 15), date(2027, 1, 2))],
                         ["2026-11-01", "2026-12-01", "2027-01-01"])

        class R:
            def __init__(self, j): self.j, self.status_code = j, 200
            def raise_for_status(self): pass
            def json(self): return self.j

        pages = [{"news": [{"id": 1, "headline": "a"}], "next_page_token": "t"}, {"news": [{"id": 2}], "next_page_token": None}]

        class S:
            def get(self, url, params=None, headers=None, timeout=None):
                return R(pages.pop(0))
        fn.time.sleep = lambda s: None
        rows = fn.fetch_range("2026-05-01T00:00:00Z", "2026-05-02T00:00:00Z", S())
        self.assertEqual([r["id"] for r in rows], [1, 2])
