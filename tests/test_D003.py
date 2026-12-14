import unittest, numpy as np
from attention import scaled_dot_product_attention

class TestD003(unittest.TestCase):
    def test_attention(self):
        Q = np.ones((3, 4))
        K = np.ones((3, 4))
        V = np.eye(3, 4)
        out, w = scaled_dot_product_attention(Q, K, V)
        self.assertEqual(out.shape, (3, 4))
        np.testing.assert_allclose(np.sum(w, axis=-1), [1.0, 1.0, 1.0], atol=1e-6)

if __name__ == "__main__":
    unittest.main()
