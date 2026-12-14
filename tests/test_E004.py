import unittest
from classification_metrics import f1_score

class TestE004(unittest.TestCase):
    def test_f1(self):
        self.assertAlmostEqual(f1_score([1, 1, 0, 0], [1, 0, 1, 0]), 0.5, places=6)

if __name__ == "__main__":
    unittest.main()
