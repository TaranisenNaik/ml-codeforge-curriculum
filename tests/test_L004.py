import math, unittest
from classification_losses import binary_cross_entropy

class TestL004(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(binary_cross_entropy([1, 0], [0.9, 0.1]), -math.log(0.9), places=5)

if __name__ == "__main__":
    unittest.main()
