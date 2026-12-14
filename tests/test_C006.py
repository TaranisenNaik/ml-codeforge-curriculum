import unittest, numpy as np
from naive_bayes import GaussianNB

class TestC006(unittest.TestCase):
    def test_gaussian_nb(self):
        X = np.array([[-5.0, -5.0], [-4.0, -6.0], [5.0, 5.0], [6.0, 4.0]])
        y = np.array([0, 0, 1, 1])
        clf = GaussianNB().fit(X, y)
        np.testing.assert_array_equal(clf.predict(np.array([[-4.5, -5.5], [5.5, 4.5]])), [0, 1])

if __name__ == "__main__":
    unittest.main()
