import unittest
from information_theory import information_gain

class TestS008(unittest.TestCase):
    def test_perfect_split(self):
        self.assertAlmostEqual(information_gain([0, 0, 1, 1], [0, 0], [1, 1]), 1.0, places=6)
    def test_no_gain(self):
        self.assertAlmostEqual(information_gain([0, 0, 1, 1], [0, 1], [0, 1]), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
