import unittest
from regression_metrics import mape_score

class TestE010(unittest.TestCase):
    def test_mape(self):
        self.assertAlmostEqual(mape_score([100.0, 200.0], [110.0, 180.0]), 10.0, places=6)

if __name__ == "__main__":
    unittest.main()
