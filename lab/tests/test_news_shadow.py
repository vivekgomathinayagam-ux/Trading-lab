"""Newsie shadow parser: event times from event_risk text."""
import unittest

from lab.news.shadow import event_times


class EventTimes(unittest.TestCase):
    def test_negated_items_are_not_events(self):
        ev = event_times("2026-11-27", ["No scheduled 10:00 ET release found",
                                        "none at 11:00 ET", "10:30 ET EIA crude inventories"])
        self.assertEqual([e.strftime("%H:%M") for e in ev], ["10:30"])

    def test_closes_and_premarket_skipped(self):
        ev = event_times("2026-11-25", ["08:30 ET PCE: already out before the open",
                                        "Fri Nov 27 13:00 ET close", "14:00 ET Fed Beige Book",
                                        "09:45 ET Chicago PMI (usual time; not confirmed by a source)"])
        self.assertEqual([e.strftime("%H:%M") for e in ev], ["09:45", "14:00"])


if __name__ == "__main__":
    unittest.main()
