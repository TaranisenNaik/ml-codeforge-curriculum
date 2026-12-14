import unittest
from activations import leaky_relu

class TestA003(unittest.TestCase):
    def test_neg_pos(self):
        self.assertAlmostEqual(leaky_relu(-2.0, alpha=0.1), -0.2, places=6)
        self.assertAlmostEqual(leaky_relu(3.0, alpha=0.1), 3.0, places=6)

if __name__ == "__main__":
    unittest.main()
