import json
import unittest
from pathlib import Path

from duration import parse_duration

CASES = json.loads((Path(__file__).parent / "fixtures" / "cases.json").read_text())


class TestParseDuration(unittest.TestCase):
    def test_valid(self):
        for text, seconds in CASES["valid"]:
            with self.subTest(text=text):
                self.assertEqual(parse_duration(text), seconds)

    def test_invalid(self):
        for text in CASES["invalid"]:
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)


if __name__ == "__main__":
    unittest.main()
