import unittest
from classification_losses import hinge_loss

class TestL006(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(hinge_loss([1, -1], [0.5, -2.0]), 0.25, places=6)

if __name__ == "__main__":
    unittest.main()
