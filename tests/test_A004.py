import math, unittest
from activations import tanh

class TestA004(unittest.TestCase):
    def test_values(self):
        self.assertAlmostEqual(tanh(0.0), 0.0, places=6)
        self.assertAlmostEqual(tanh(1.0), math.tanh(1.0), places=6)

if __name__ == "__main__":
    unittest.main()
