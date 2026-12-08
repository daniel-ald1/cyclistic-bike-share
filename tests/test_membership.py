import unittest

from membership import break_even_rides


class MembershipTest(unittest.TestCase):
    def test_thresholds(self):
        for minutes, expected in [(10, 48), (20, 29), (40, 16), (45, 15), (46, 15)]:
            with self.subTest(minutes=minutes):
                self.assertEqual(break_even_rides(minutes), expected)

    def test_short_ride_rounds_up_to_next_ride(self):
        rides = break_even_rides(10)
        self.assertLess((rides - 1) * 300, 14_390)
        self.assertGreaterEqual(rides * 300, 14_390)

    def test_zero_minutes_are_rejected(self):
        with self.assertRaises(ValueError):
            break_even_rides(0)
