import unittest, numpy as np
from optimizers import clip_gradients

class TestG013(unittest.TestCase):
    def test_clip(self):
        out = clip_gradients(np.array([3.0, 4.0]), max_norm=2.5)
        np.testing.assert_allclose(out, [1.5, 2.0])
    def test_no_clip(self):
        out = clip_gradients(np.array([1.0, 0.0]), max_norm=5.0)
        np.testing.assert_allclose(out, [1.0, 0.0])

if __name__ == "__main__":
    unittest.main()
