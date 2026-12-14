import unittest, numpy as np
from initialization import he_init

class TestN006(unittest.TestCase):
    def test_variance(self):
        W = he_init(200, 100, seed=42)
        self.assertEqual(W.shape, (200, 100))
        self.assertAlmostEqual(float(np.var(W)), 2.0 / 200.0, delta=0.003)

if __name__ == "__main__":
    unittest.main()
