import unittest, numpy as np
from normalization import layer_norm_forward

class TestN010(unittest.TestCase):
    def test_ln(self):
        X = np.array([[1.0, 2.0, 3.0], [10.0, 20.0, 30.0]])
        out = layer_norm_forward(X, np.ones(3), np.zeros(3))
        np.testing.assert_allclose(np.mean(out, axis=-1), [0.0, 0.0], atol=1e-6)

if __name__ == "__main__":
    unittest.main()
