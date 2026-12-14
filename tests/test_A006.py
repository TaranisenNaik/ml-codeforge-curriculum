import unittest
from activations import gelu

class TestA006(unittest.TestCase):
    def test_values(self):
        self.assertAlmostEqual(gelu(0.0), 0.0, places=5)
        self.assertAlmostEqual(gelu(1.0), 0.841345, places=3)

if __name__ == "__main__":
    unittest.main()
