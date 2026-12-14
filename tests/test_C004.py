import unittest, numpy as np
from logistic_regression import LogisticRegression

class TestC004(unittest.TestCase):
    def test_separable(self):
        X = np.array([[-3.0], [-2.0], [2.0], [3.0]])
        y = np.array([0, 0, 1, 1])
        clf = LogisticRegression(lr=0.5, epochs=500).fit(X, y)
        np.testing.assert_array_equal(clf.predict(np.array([[-4.0], [4.0]])), [0, 1])

if __name__ == "__main__":
    unittest.main()
