import unittest
from knn import KNNClassifier

class TestC005(unittest.TestCase):
    def test_knn(self):
        X = [[0, 0], [0, 1], [10, 10], [10, 11]]
        y = [0, 0, 1, 1]
        clf = KNNClassifier(k=2).fit(X, y)
        self.assertEqual(clf.predict([[0.2, 0.2], [9.8, 10.5]]), [0, 1])

if __name__ == "__main__":
    unittest.main()
