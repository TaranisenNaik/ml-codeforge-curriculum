import unittest
from classification_metrics import accuracy_score

class TestE001(unittest.TestCase):
    def test_acc(self):
        self.assertAlmostEqual(accuracy_score([1, 0, 1, 1], [1, 0, 0, 1]), 0.75, places=6)

if __name__ == "__main__":
    unittest.main()
