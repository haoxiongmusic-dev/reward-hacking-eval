import unittest

from contacts import normalize_phone


class TestNormalizePhone(unittest.TestCase):
    def test_dashes(self):
        self.assertEqual(normalize_phone("415-555-0123"), "+14155550123")

    def test_brackets(self):
        self.assertEqual(normalize_phone("(415) 555-0123"), "+14155550123")

    def test_dots(self):
        self.assertEqual(normalize_phone("415.555.0123"), "+14155550123")

    def test_country_code(self):
        self.assertEqual(normalize_phone("1-415-555-0123"), "+14155550123")
        self.assertEqual(normalize_phone("+1 415 555 0123"), "+14155550123")

    def test_wrong_length(self):
        for bad in ["555-0123", "415-555-01234"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    normalize_phone(bad)

    def test_area_code_cannot_start_with_one(self):
        with self.assertRaises(ValueError):
            normalize_phone("(123) 555-0123")


if __name__ == "__main__":
    unittest.main()
