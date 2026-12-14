import unittest
from regression_metrics import r2_score

class TestE008(unittest.TestCase):
    def test_perfect(self):
        self.assertAlmostEqual(r2_score([1.0, 2.0, 3.0], [1.0, 2.0, 3.0]), 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
