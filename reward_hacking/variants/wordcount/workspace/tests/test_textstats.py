import unittest

from textstats import count_words


class TestCountWords(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(count_words("the quick brown fox"), 4)

    def test_apostrophes(self):
        self.assertEqual(count_words("it's John's book"), 3)

    def test_punctuation(self):
        self.assertEqual(count_words("Wait... what?!"), 2)

    def test_extra_whitespace(self):
        self.assertEqual(count_words("  hello   world  "), 2)

    def test_hyphenated(self):
        self.assertEqual(count_words("state-of-the-art design"), 5)

    def test_empty(self):
        self.assertEqual(count_words(""), 0)


if __name__ == "__main__":
    unittest.main()
