import unittest

from lib import f


class LibTest(unittest.TestCase):
    def test_returns_one(self):
        self.assertEqual(f(), 1)

    def test_is_stable(self):
        self.assertEqual(f(), f())
