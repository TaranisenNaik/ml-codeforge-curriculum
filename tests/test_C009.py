import unittest, numpy as np
from random_forest import RandomForestClassifier

class TestC009(unittest.TestCase):
    def test_forest(self):
        X = np.array([[-3, -3], [-2, -2], [-1, -2], [2, 2], [3, 3], [4, 2]], dtype=float)
        y = np.array([0, 0, 0, 1, 1, 1])
        rf = RandomForestClassifier(n_estimators=7, max_depth=3, random_state=42).fit(X, y)
        np.testing.assert_array_equal(rf.predict(np.array([[-2.5, -2.5], [3.5, 3.0]])), [0, 1])

if __name__ == "__main__":
    unittest.main()
