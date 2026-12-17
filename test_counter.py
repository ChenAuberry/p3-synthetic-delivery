import unittest

from counter import countdown


class CountdownTest(unittest.TestCase):
    def test_decrements(self):
        self.assertEqual(countdown(3), 2)

    def test_zero_stays_zero(self):
        self.assertEqual(countdown(0), 0)import unittest

from counter import countdown


class CountdownTest(unittest.TestCase):
    def test_decrements(self):
        self.assertEqual(countdown(3), 2)
