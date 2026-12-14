import unittest
from classification_metrics import precision_score

class TestE002(unittest.TestCase):
    def test_prec(self):
        self.assertAlmostEqual(precision_score([1, 0, 1, 0], [1, 1, 1, 0]), 2.0 / 3.0, places=6)

if __name__ == "__main__":
    unittest.main()
