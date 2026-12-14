import unittest
from classification_metrics import confusion_matrix

class TestE005(unittest.TestCase):
    def test_cm(self):
        self.assertEqual(confusion_matrix([0, 0, 1, 1], [0, 1, 0, 1]), [[1, 1], [1, 1]])

if __name__ == "__main__":
    unittest.main()
