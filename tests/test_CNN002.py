import unittest, numpy as np
from convolution import pad2d

class TestCNN002(unittest.TestCase):
    def test_pad(self):
        out = pad2d(np.ones((2, 2)), 1)
        self.assertEqual(out.shape, (4, 4))
        self.assertEqual(out[0, 0], 0.0)
        self.assertEqual(out[1, 1], 1.0)

if __name__ == "__main__":
    unittest.main()
