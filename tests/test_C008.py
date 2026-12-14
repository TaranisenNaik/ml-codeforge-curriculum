import unittest, numpy as np
from decision_tree import DecisionTreeClassifier

class TestC008(unittest.TestCase):
    def test_xor_like(self):
        X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
        y = np.array([0, 1, 1, 0])
        clf = DecisionTreeClassifier(max_depth=3).fit(X, y)
        np.testing.assert_array_equal(clf.predict(X), y)

if __name__ == "__main__":
    unittest.main()
