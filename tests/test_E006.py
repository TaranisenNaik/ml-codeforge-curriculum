import unittest
from roc_auc import roc_curve

class TestE006(unittest.TestCase):
    def test_endpoints(self):
        fpr, tpr, _ = roc_curve([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9])
        self.assertAlmostEqual(fpr[0], 0.0, places=6)
        self.assertAlmostEqual(tpr[-1], 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
