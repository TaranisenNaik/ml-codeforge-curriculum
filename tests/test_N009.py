import unittest, numpy as np
from normalization import batch_norm_forward

class TestN009(unittest.TestCase):
    def test_bn(self):
        X = np.array([[1.0, 10.0], [3.0, 20.0], [5.0, 30.0]])
        out = batch_norm_forward(X, np.ones(2), np.zeros(2))
        np.testing.assert_allclose(np.mean(out, axis=0), [0.0, 0.0], atol=1e-6)
        np.testing.assert_allclose(np.std(out, axis=0), [1.0, 1.0], atol=1e-4)

if __name__ == "__main__":
    unittest.main()
