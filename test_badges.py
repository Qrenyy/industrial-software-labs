import unittest

from badges import earned_badges


def distinct_events(kind, count):
    return [{"kind": kind, "id": str(index)} for index in range(count)]


class BadgesTests(unittest.TestCase):
    def codes(self, events):
        return [badge["code"] for badge in earned_badges(events)]

    def test_empty_and_unknown_events_yield_no_badges(self):
        self.assertEqual(self.codes([]), [])
        self.assertEqual(self.codes(distinct_events("login", 10)), [])

    def test_first_and_fifth_lab_thresholds(self):
        self.assertEqual(self.codes(distinct_events("lab_submitted", 1)), ["first-lab"])
        self.assertEqual(self.codes(distinct_events("lab_submitted", 4)), ["first-lab"])
        self.assertEqual(self.codes(distinct_events("lab_submitted", 5)),
                         ["first-lab", "lab-regular"])

    def test_three_distinct_reviews_are_required(self):
        reviews = distinct_events("review_helped", 3)
        self.assertEqual(self.codes(reviews[:2] * 2), [])
        self.assertEqual(self.codes(reviews), ["review-helper"])

    def test_repeated_delivery_and_independent_event_types(self):
        labs = distinct_events("lab_submitted", 5)
        reviews = distinct_events("review_helped", 3)
        self.assertEqual(self.codes(labs + reviews + labs + reviews),
                         ["first-lab", "lab-regular", "review-helper"])
