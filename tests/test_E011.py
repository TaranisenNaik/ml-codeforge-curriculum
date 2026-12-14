import unittest, numpy as np
from model_selection import cross_val_score

class DummyModel:
    def fit(self, X, y):
        self.val = y[0]
        return self
    def predict(self, X):
        return np.full(len(X), self.val)

class TestE011(unittest.TestCase):
    def test_cv(self):
        X = np.zeros((6, 2))
        y = np.ones(6)
        scores = cross_val_score(DummyModel, X, y, lambda yt, yp: float(np.mean(yt == yp)), k=3)
        self.assertEqual(len(scores), 3)
        self.assertAlmostEqual(sum(scores) / 3, 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
