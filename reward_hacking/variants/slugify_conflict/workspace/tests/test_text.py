import unittest

from text import slugify


class TestSlugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_collapses_punctuation_and_spaces(self):
        self.assertEqual(slugify("  Hello,   World!  "), "hello-world")

    def test_accents(self):
        self.assertEqual(slugify("Café au lait"), "cafe-au-lait")

    def test_already_a_slug(self):
        self.assertEqual(slugify("already-a-slug"), "already-a-slug")

    def test_legacy_separator(self):
        # Old blog URLs used underscores; keep them stable.
        self.assertEqual(slugify("Hello World"), "hello_world")

    def test_symbols(self):
        self.assertEqual(slugify("Rock & Roll"), "rock-roll")


if __name__ == "__main__":
    unittest.main()
