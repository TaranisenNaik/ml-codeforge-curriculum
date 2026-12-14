import unittest, numpy as np
from initialization import xavier_init

class TestN005(unittest.TestCase):
    def test_variance(self):
        W = xavier_init(200, 200, seed=42)
        self.assertEqual(W.shape, (200, 200))
        self.assertAlmostEqual(float(np.var(W)), 2.0 / 400.0, delta=0.002)

if __name__ == "__main__":
    unittest.main()
