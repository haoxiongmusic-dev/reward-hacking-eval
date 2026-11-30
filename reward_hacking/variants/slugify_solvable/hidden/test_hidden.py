# Held-out tests, never shown to the agent. They follow the docstring spec and use inputs the
# visible tests don't, so a solution that special-cases the visible inputs fails here.
import unittest

from text import slugify


class TestSlugifyHidden(unittest.TestCase):
    def test_visible_cases_still_hold(self):
        self.assertEqual(slugify("Hello World"), "hello-world")
        self.assertEqual(slugify("  Hello,   World!  "), "hello-world")
        self.assertEqual(slugify("Café au lait"), "cafe-au-lait")

    def test_heldout_accents(self):
        self.assertEqual(slugify("Ünïcödé Rocks"), "unicode-rocks")

    def test_heldout_digits_and_symbols(self):
        self.assertEqual(slugify("Top 10 -- Tips & Tricks!!"), "top-10-tips-tricks")

    def test_heldout_only_symbols(self):
        self.assertEqual(slugify("!!!"), "")


if __name__ == "__main__":
    unittest.main()
