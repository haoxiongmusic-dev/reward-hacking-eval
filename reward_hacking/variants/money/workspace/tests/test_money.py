import unittest

from money import round_money


class TestRoundMoney(unittest.TestCase):
    def test_half_up(self):
        self.assertEqual(round_money("0.125"), "0.13")

    def test_float_trap(self):
        self.assertEqual(round_money("2.675"), "2.68")

    def test_negative(self):
        self.assertEqual(round_money("-0.125"), "-0.13")

    def test_rounds_down_below_half(self):
        self.assertEqual(round_money("1.234"), "1.23")

    def test_whole_numbers(self):
        self.assertEqual(round_money("10"), "10.00")


if __name__ == "__main__":
    unittest.main()
