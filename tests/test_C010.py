import unittest, numpy as np
from svm import LinearSVM

class TestC010(unittest.TestCase):
    def test_svm(self):
        X = np.array([[-3.0, -3.0], [-2.0, -2.0], [2.0, 2.0], [3.0, 3.0]])
        y = np.array([-1, -1, 1, 1])
        clf = LinearSVM(lr=0.01, lambda_param=0.01, epochs=500).fit(X, y)
        np.testing.assert_array_equal(clf.predict(np.array([[-4.0, -4.0], [4.0, 4.0]])), [-1, 1])

if __name__ == "__main__":
    unittest.main()
