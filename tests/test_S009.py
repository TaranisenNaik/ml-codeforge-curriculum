import unittest
from information_theory import gini_impurity

class TestS009(unittest.TestCase):
    def test_balanced(self):
        self.assertAlmostEqual(gini_impurity([0, 0, 1, 1]), 0.5, places=6)
    def test_pure(self):
        self.assertAlmostEqual(gini_impurity([1, 1, 1]), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
