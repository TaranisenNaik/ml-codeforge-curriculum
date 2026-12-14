import unittest, numpy as np
from decision_tree import find_best_split

class TestC007(unittest.TestCase):
    def test_split(self):
        X = np.array([[1.0, 5.0], [2.0, 5.0], [8.0, 5.0], [9.0, 5.0]])
        y = np.array([0, 0, 1, 1])
        feat, thresh, gain = find_best_split(X, y)
        self.assertEqual(feat, 0)
        self.assertTrue(2.0 <= thresh <= 8.0)
        self.assertTrue(gain > 0.0)

if __name__ == "__main__":
    unittest.main()
