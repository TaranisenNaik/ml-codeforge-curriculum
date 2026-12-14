import unittest
from roc_auc import roc_auc_score

class TestE007(unittest.TestCase):
    def test_perfect(self):
        self.assertAlmostEqual(roc_auc_score([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9]), 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
