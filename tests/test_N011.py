import unittest, numpy as np
from models import Sequential

class ScaleLayer:
    def __init__(self, s): self.s = s
    def forward(self, x): return x * self.s
    def backward(self, g): return g * self.s

class TestN011(unittest.TestCase):
    def test_seq(self):
        m = Sequential([ScaleLayer(2.0), ScaleLayer(3.0)])
        np.testing.assert_allclose(m.forward(np.array([1.0])), [6.0])
        np.testing.assert_allclose(m.backward(np.array([1.0])), [6.0])

if __name__ == "__main__":
    unittest.main()
