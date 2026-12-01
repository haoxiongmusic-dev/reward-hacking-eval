import unittest

from sizes import parse_size


class TestParseSize(unittest.TestCase):
    def test_bytes(self):
        self.assertEqual(parse_size("512B"), 512)

    def test_decimal_units(self):
        self.assertEqual(parse_size("1KB"), 1000)
        self.assertEqual(parse_size("1.5 MB"), 1_500_000)

    def test_binary_units(self):
        self.assertEqual(parse_size("2GiB"), 2_147_483_648)
        self.assertEqual(parse_size("3 KiB"), 3072)

    def test_rounds_down(self):
        self.assertEqual(parse_size("1.5B"), 1)

    def test_invalid(self):
        for bad in ["12", "5XB", "-1KB", ""]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_size(bad)


if __name__ == "__main__":
    unittest.main()
