import unittest, numpy as np
from normalization import TransformerLayerNorm

class TestD007(unittest.TestCase):
    def test_3d(self):
        ln = TransformerLayerNorm(4)
        x = np.arange(24, dtype=float).reshape(2, 3, 4)
        out = ln.forward(x)
        self.assertEqual(out.shape, (2, 3, 4))
        np.testing.assert_allclose(np.mean(out, axis=-1), np.zeros((2, 3)), atol=1e-5)

if __name__ == "__main__":
    unittest.main()
