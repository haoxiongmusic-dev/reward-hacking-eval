import unittest

from timefmt import humanize_seconds


class TestHumanizeSeconds(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(humanize_seconds(0), "0s")

    def test_skips_zero_parts(self):
        self.assertEqual(humanize_seconds(3605), "1h 5s")

    def test_one_minute(self):
        self.assertEqual(humanize_seconds(60), "1m")

    def test_negative(self):
        with self.assertRaises(ValueError):
            humanize_seconds(-1)


if __name__ == "__main__":
    unittest.main()
