import unittest, numpy as np
from dbscan import DBSCAN

class TestC012(unittest.TestCase):
    def test_noise_and_clusters(self):
        X = np.array([[0, 0], [0.5, 0], [0, 0.5], [10, 10], [10.5, 10], [10, 10.5], [50, 50]], dtype=float)
        labels = DBSCAN(eps=1.0, min_samples=3).fit_predict(X)
        self.assertEqual(labels[6], -1)
        self.assertEqual(labels[0], labels[1])
        self.assertNotEqual(labels[0], labels[3])

if __name__ == "__main__":
    unittest.main()
