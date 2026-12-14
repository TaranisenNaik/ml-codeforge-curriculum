import unittest, numpy as np
from model_selection import grid_search

class ConstModel:
    def __init__(self, pred=0):
        self.pred = pred
    def fit(self, X, y):
        return self
    def predict(self, X):
        return np.full(len(X), self.pred)

class TestE012(unittest.TestCase):
    def test_grid(self):
        X = np.zeros((6, 1))
        y = np.ones(6)
        params, score = grid_search(ConstModel, {"pred": [0, 1]}, X, y, lambda yt, yp: float(np.mean(yt == yp)), k=3)
        self.assertEqual(params, {"pred": 1})
        self.assertAlmostEqual(score, 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
