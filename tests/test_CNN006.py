import unittest, numpy as np
from layers import Flatten

class TestCNN006(unittest.TestCase):
    def test_roundtrip(self):
        f = Flatten()
        x = np.arange(24).reshape(2, 3, 4)
        y = f.forward(x)
        self.assertEqual(y.shape, (2, 12))
        self.assertEqual(f.backward(y).shape, (2, 3, 4))

if __name__ == "__main__":
    unittest.main()
