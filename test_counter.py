import unittest

from counter import countdown


class CountdownTest(unittest.TestCase):
    def test_decrements(self):
        self.assertEqual(countdown(3), 2)
