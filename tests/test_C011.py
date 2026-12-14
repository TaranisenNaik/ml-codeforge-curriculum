import unittest, numpy as np
from kmeans import KMeans

class TestC011(unittest.TestCase):
    def test_clusters(self):
        X = np.array([[0, 0], [0, 1], [1, 0], [10, 10], [10, 11], [11, 10]], dtype=float)
        km = KMeans(k=2, random_state=0).fit(X)
        labels = km.predict(X)
        self.assertEqual(labels[0], labels[1])
        self.assertEqual(labels[3], labels[4])
        self.assertNotEqual(labels[0], labels[3])

if __name__ == "__main__":
    unittest.main()
