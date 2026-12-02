"""LoopHealth: the heartbeat must not read 'ok' after a session of failed in-hours loops (Dec 1-2 2026)."""
import unittest
from datetime import datetime, timedelta

from engine.health import LoopHealth


class TestLoopHealth(unittest.TestCase):
    def setUp(self):
        self.t = datetime(2026, 12, 1, 9, 59)

    def test_fresh_is_ok(self):
        self.assertEqual(LoopHealth().status(), "ok")

    def test_dec1_sequence_stays_degraded_after_close(self):
        h = LoopHealth()
        for i in range(360):  # every in-hours loop fails with the 401
            h.record_error(self.t + timedelta(minutes=i), True, "401 Client Error balances")
        h.record_ok(datetime(2026, 12, 1, 16, 5), False)  # off-hours loop makes no broker call
        self.assertEqual(h.status(), "degraded")
        self.assertEqual(h.fields()["errors_since_ok"], 360)
        self.assertIn("401", h.fields()["last_error"])
        h.record_ok(datetime(2026, 12, 2, 6, 0), False)  # next morning, still before the open
        self.assertEqual(h.status(), "degraded")

    def test_good_in_hours_loop_clears(self):
        h = LoopHealth()
        h.record_error(self.t, True, "x")
        h.record_ok(self.t + timedelta(minutes=1), True)
        self.assertEqual(h.status(), "ok")
        self.assertEqual(h.fail_streak, 0)

    def test_off_hours_error_does_not_degrade_session(self):
        h = LoopHealth()
        h.record_error(datetime(2026, 12, 1, 18, 0), False, "push failed")
        self.assertEqual(h.status(), "ok")
        self.assertEqual(h.last_error, "push failed")

    def test_alert_schedule(self):
        h = LoopHealth()
        sent = []
        for i in range(1, 130):
            h.record_error(self.t, True, "e")
            if h.should_alert():
                sent.append(i)
        self.assertEqual(sent, [1, 5, 60, 120])


class TestWorkerWiring(unittest.TestCase):
    def test_worker_uses_health_for_ok_heartbeat(self):
        src = open("engine/worker.py").read()
        self.assertNotIn('ledger.heartbeat("ok"', src)
        self.assertIn("ledger.heartbeat(health.status()", src)
        # order path untouched: still risk-checked before place
        self.assertLess(src.index("risk.check(order, acct)"), src.index("broker.place(order)"))


if __name__ == "__main__":
    unittest.main()
