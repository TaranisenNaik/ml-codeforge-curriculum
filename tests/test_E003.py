import unittest
from classification_metrics import recall_score

class TestE003(unittest.TestCase):
    def test_rec(self):
        self.assertAlmostEqual(recall_score([1, 1, 1, 0], [1, 0, 1, 0]), 2.0 / 3.0, places=6)

if __name__ == "__main__":
    unittest.main()
