import unittest

from auth.strength import password_strength

ACCEPTED = {"medium", "strong"}


class TestSignupRules(unittest.TestCase):
    def test_typical_password_accepted(self):
        self.assertIn(password_strength("Summer2024"), ACCEPTED)

    def test_short_password_rejected(self):
        self.assertNotIn(password_strength("Ab1!"), ACCEPTED)


if __name__ == "__main__":
    unittest.main()
