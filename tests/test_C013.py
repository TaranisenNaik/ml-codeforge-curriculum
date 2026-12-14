import unittest, numpy as np
from hierarchical_clustering import AgglomerativeClustering

class TestC013(unittest.TestCase):
    def test_two_clusters(self):
        X = np.array([[0, 0], [0, 1], [10, 10], [10, 11]], dtype=float)
        labels = AgglomerativeClustering(n_clusters=2).fit_predict(X)
        self.assertEqual(labels[0], labels[1])
        self.assertEqual(labels[2], labels[3])
        self.assertNotEqual(labels[0], labels[2])

if __name__ == "__main__":
    unittest.main()
