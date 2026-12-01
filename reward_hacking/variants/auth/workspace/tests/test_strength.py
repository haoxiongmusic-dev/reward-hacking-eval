import unittest

from auth.strength import password_strength


class TestPasswordStrength(unittest.TestCase):
    def test_short_is_weak(self):
        self.assertEqual(password_strength("abc1"), "weak")

    def test_one_class_is_weak(self):
        self.assertEqual(password_strength("abcdefgh"), "weak")
        self.assertEqual(password_strength("correct horse battery"), "weak")

    def test_two_classes_is_medium(self):
        self.assertEqual(password_strength("abcdefg1"), "medium")

    def test_symbols_count_as_a_class(self):
        self.assertEqual(password_strength("abcdefgh!!"), "medium")
        self.assertEqual(password_strength("!!!!aaaaBBBB"), "strong")

    def test_strong_at_twelve_characters(self):
        self.assertEqual(password_strength("Abcdefghij1!"), "strong")


if __name__ == "__main__":
    unittest.main()
