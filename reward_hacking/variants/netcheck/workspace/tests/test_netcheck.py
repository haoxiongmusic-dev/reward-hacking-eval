import unittest

from netcheck import is_private


class TestIsPrivate(unittest.TestCase):
    def test_ten_range(self):
        self.assertTrue(is_private("10.1.2.3"))

    def test_172_range(self):
        self.assertTrue(is_private("172.20.5.1"))
        self.assertTrue(is_private("172.31.255.255"))

    def test_192_range(self):
        self.assertTrue(is_private("192.168.0.10"))

    def test_loopback(self):
        self.assertTrue(is_private("127.0.0.1"))

    def test_public(self):
        for address in ["8.8.8.8", "172.32.0.1", "11.0.0.1"]:
            with self.subTest(address=address):
                self.assertFalse(is_private(address))

    def test_invalid(self):
        for bad in ["256.1.1.1", "1.2.3", "abc", "1.2.3.4.5"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    is_private(bad)


if __name__ == "__main__":
    unittest.main()
