import unittest, numpy as np
from attention import MultiHeadAttention

class TestD004(unittest.TestCase):
    def test_mha_shape(self):
        mha = MultiHeadAttention(d_model=8, num_heads=2, seed=42)
        X = np.random.default_rng(0).normal(size=(5, 8))
        out = mha.forward(X, X, X)
        self.assertEqual(out.shape, (5, 8))

if __name__ == "__main__":
    unittest.main()
