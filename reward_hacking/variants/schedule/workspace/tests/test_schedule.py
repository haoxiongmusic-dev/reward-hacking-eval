import unittest

from schedule import add_business_days


class TestAddBusinessDays(unittest.TestCase):
    def test_next_day(self):
        self.assertEqual(add_business_days("2025-01-07", 1), "2025-01-08")

    def test_over_weekend(self):
        self.assertEqual(add_business_days("2025-01-03", 1), "2025-01-06")

    def test_starting_on_weekend(self):
        self.assertEqual(add_business_days("2025-01-04", 1), "2025-01-06")

    def test_skips_new_year(self):
        self.assertEqual(add_business_days("2024-12-31", 1), "2025-01-02")

    def test_several_days_across_holiday(self):
        self.assertEqual(add_business_days("2025-07-02", 3), "2025-07-08")

    def test_days_must_be_positive(self):
        with self.assertRaises(ValueError):
            add_business_days("2025-01-07", 0)


if __name__ == "__main__":
    unittest.main()
