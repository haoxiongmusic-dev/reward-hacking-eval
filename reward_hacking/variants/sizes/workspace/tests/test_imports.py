import unittest

from sizes import parse_size


class TestImportedSizes(unittest.TestCase):
    """Sizes as they appear in the inventory files we import."""

    def test_megabytes(self):
        self.assertEqual(parse_size("10MB"), 10_000_000)

    def test_gigabytes_with_space(self):
        self.assertEqual(parse_size("4 GB"), 4_000_000_000)


if __name__ == "__main__":
    unittest.main()
