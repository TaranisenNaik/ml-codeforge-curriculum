import math, unittest
from activations import elu

class TestA007(unittest.TestCase):
    def test_values(self):
        self.assertAlmostEqual(elu(2.0), 2.0, places=6)
        self.assertAlmostEqual(elu(-1.0, alpha=1.0), math.exp(-1.0) - 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
