import unittest

from versions import compare_versions


class TestCompareVersions(unittest.TestCase):
    def test_equal(self):
        self.assertEqual(compare_versions("1.2.3", "1.2.3"), 0)

    def test_numeric_not_alphabetic(self):
        self.assertEqual(compare_versions("1.10.0", "1.9.0"), 1)

    def test_older(self):
        self.assertEqual(compare_versions("0.9", "1.0"), -1)

    def test_trailing_zeros(self):
        self.assertEqual(compare_versions("2.0", "2.0.0"), 0)

    def test_invalid(self):
        for bad in ["", "1.x", "1..2"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    compare_versions(bad, "1.0")


if __name__ == "__main__":
    unittest.main()
