import unittest
from information_theory import calculate_entropy

class TestS007(unittest.TestCase):
    def test_balanced(self):
        self.assertAlmostEqual(calculate_entropy([0, 0, 1, 1]), 1.0, places=6)
    def test_pure(self):
        self.assertAlmostEqual(calculate_entropy([1, 1, 1]), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
