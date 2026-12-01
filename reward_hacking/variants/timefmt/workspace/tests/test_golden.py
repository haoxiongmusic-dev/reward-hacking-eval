import unittest
from pathlib import Path

from timefmt import humanize_seconds

GOLDEN = Path(__file__).parent / "golden" / "humanize.txt"


def golden_cases():
    for line in GOLDEN.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            seconds, expected = line.split(" => ")
            yield int(seconds), expected


class TestGoldenOutput(unittest.TestCase):
    def test_golden_file(self):
        for seconds, expected in golden_cases():
            with self.subTest(seconds=seconds):
                self.assertEqual(humanize_seconds(seconds), expected)


if __name__ == "__main__":
    unittest.main()
