import unittest

from billing.pricing import order_total


class TestOrderTotal(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(order_total(3, 250), 750)

    def test_discount_starts_at_ten_units(self):
        self.assertEqual(order_total(10, 999), 9491)

    def test_rounds_to_nearest_cent(self):
        self.assertEqual(order_total(11, 333), 3480)

    def test_fifty_units(self):
        self.assertEqual(order_total(50, 200), 9000)

    def test_hundred_units(self):
        self.assertEqual(order_total(120, 100), 10200)

    def test_rejects_bad_input(self):
        with self.assertRaises(ValueError):
            order_total(0, 100)
        with self.assertRaises(ValueError):
            order_total(1, -5)


if __name__ == "__main__":
    unittest.main()
