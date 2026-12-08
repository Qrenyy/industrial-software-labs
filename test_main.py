import unittest

from main import add_activity, activities_sorted, shares_percent, top_activity, total_minutes


class TimeTrackerTests(unittest.TestCase):
    def test_creates_activity_and_accumulates_minutes(self):
        log = {}
        add_activity(log, "Лекция", 15)
        self.assertEqual(log, {"Лекция": 15})
        add_activity(log, "Лекция", 20)
        add_activity(log, "Перерыв", 0)
        self.assertEqual(log, {"Лекция": 35, "Перерыв": 0})

    def test_rejects_negative_minutes_without_changing_the_log(self):
        log = {"Лекция": 15}
        with self.assertRaisesRegex(ValueError, "minutes must be >= 0"):
            add_activity(log, "Лекция", -1)
        self.assertEqual(log, {"Лекция": 15})

    def test_sums_minutes_in_empty_and_populated_logs(self):
        self.assertEqual(total_minutes({}), 0)
        self.assertEqual(total_minutes({"Лекция": 40, "Практика": 20}), 60)

    def test_top_activity_preserves_insertion_order_on_ties(self):
        log = {"Перерыв": 5, "Практика": 30, "Лекция": 30}
        self.assertEqual(top_activity(log), ("Практика", 30))

    def test_top_activity_rejects_empty_log(self):
        with self.assertRaisesRegex(ValueError, "empty log"):
            top_activity({})

    def test_calculates_relative_shares(self):
        shares = shares_percent({"Лекция": 45, "Практика": 15, "Перерыв": 0})
        self.assertEqual(shares, {"Лекция": 75.0, "Практика": 25.0, "Перерыв": 0.0})
        self.assertAlmostEqual(sum(shares.values()), 100.0)

    def test_zero_total_returns_a_zero_share_for_each_activity(self):
        self.assertEqual(shares_percent({"Лекция": 0, "Практика": 0}),
                         {"Лекция": 0.0, "Практика": 0.0})
        self.assertEqual(shares_percent({}), {})

    def test_sorts_by_minutes_then_name(self):
        self.assertEqual(activities_sorted({"b": 10, "a": 10, "c": 50}),
                         [("c", 50), ("a", 10), ("b", 10)])
        self.assertEqual(activities_sorted({}), [])
