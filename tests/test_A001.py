import unittest
from activations import sigmoid

class TestA001(unittest.TestCase):
    def test_zero(self):
        self.assertAlmostEqual(sigmoid(0.0), 0.5, places=6)
    def test_extreme(self):
        self.assertAlmostEqual(sigmoid(1000.0), 1.0, places=6)
        self.assertAlmostEqual(sigmoid(-1000.0), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
