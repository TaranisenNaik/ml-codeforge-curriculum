import unittest
from regression_metrics import adjusted_r2_score

class TestE009(unittest.TestCase):
    def test_perfect(self):
        self.assertAlmostEqual(adjusted_r2_score([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], n_features=1), 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
