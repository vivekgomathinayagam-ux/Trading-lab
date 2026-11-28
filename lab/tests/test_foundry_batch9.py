"""Batch 9 (H32 gap reclaim, H33 regime-aligned ORB): no look-ahead, costs, hand-built cases."""
import unittest

import numpy as np
import pandas as pd

from lab.foundry import batch9 as b9
from lab.foundry.rules import COST
from lab.tests.test_foundry_batch8 import perturb_after, random_sess, sess


class NoLookAhead(unittest.TestCase):
    def test_reclaim_and_orb_ignore_future_bars(self):
        for seed in range(60):
            s = random_sess(seed)
            for k in (10, 25, 40):
                t = perturb_after(s, k, seed)
                for g in (0.005, 0.01):
                    a, b = b9.reclaim(s, g), b9.reclaim(t, g)
                    if a and a[1] < k:
                        self.assertEqual(a, b)
                for reg in ("bull", "bear"):
                    a = [(x["cell"], x["sig_m"]) for x in b9.orb_session(s, "X", reg) if x["sig_m"] < (k - 1) * 5]
                    b = [(x["cell"], x["sig_m"]) for x in b9.orb_session(t, "X", reg) if x["sig_m"] < (k - 1) * 5]
                    self.assertEqual(a, b)

    def test_regime_uses_prior_closes_only(self):
        idx = [f"d{i:04d}" for i in range(260)]
        c = pd.Series(np.linspace(100, 200, 260), index=idx)
        r1 = b9.regimes(c)
        c2 = c.copy()
        c2.iloc[230:] = 1.0          # crash from day 230 on
        r2 = b9.regimes(c2)
        for d in idx[:231]:          # day 230's regime depends only on closes up to day 229
            self.assertEqual(r1.get(d), r2.get(d))
        self.assertNotIn(idx[199], r1)   # needs 200 prior closes
        self.assertIn(idx[200], r1)


class Cases(unittest.TestCase):
    def test_gap_up_reclaim(self):
        # gap +1.2%, dip to -0.7% under the open, then a close back over the open at the 6th bar
        closes = [101.2, 100.8, 100.5, 100.6, 101.0, 101.3, 101.6] + [102.0] * 71
        s = sess(closes, pc=100.0, wick=0.0)
        r = b9.reclaim(s, 0.01)
        self.assertEqual(r, (1, 5))
        tr = b9.h32([s], "X")
        cells = {x["cell"] for x in tr}
        self.assertIn("with_G1.0_eod", cells)
        self.assertIn("fade_G0.5_stop0.5", cells)
        w = [x for x in tr if x["cell"] == "with_G1.0_eod"][0]
        self.assertGreater(w["gross"], 0)
        self.assertAlmostEqual(w["gross"] - w["net"], COST)
        f = [x for x in tr if x["cell"] == "fade_G1.0_stop0.5"][0]
        self.assertEqual(f["why"], "stop")

    def test_no_reclaim_without_against_move(self):
        closes = [101.2, 101.3, 101.5] + [101.8] * 75
        self.assertIsNone(b9.reclaim(sess(closes, pc=100.0, wick=0.0), 0.005))

    def test_orb_aligned_short_on_bear(self):
        closes = [100, 100.1, 99.9, 99.5, 99.0] + list(np.linspace(98.9, 97.5, 73))
        tr = b9.orb_session(sess(closes, pc=100.0, wick=0.0), "X", "bear")
        self.assertEqual([x["cell"] for x in tr], ["aligned_short"])
        self.assertGreater(tr[0]["gross"], 0)
        tr = b9.orb_session(sess(closes, pc=100.0, wick=0.0), "X", "bull")
        self.assertEqual([x["cell"] for x in tr], ["counter_short"])

    def test_decision_count(self):
        self.assertEqual(sum(len(v) for v in b9.DECISION.values()), b9.N_DECISION)


if __name__ == "__main__":
    unittest.main()
