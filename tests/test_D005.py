import unittest, numpy as np
from transformer import FeedForwardNetwork

class TestD005(unittest.TestCase):
    def test_ffn(self):
        ffn = FeedForwardNetwork(8, 16, seed=0)
        out = ffn.forward(np.ones((3, 8)))
        self.assertEqual(out.shape, (3, 8))

if __name__ == "__main__":
    unittest.main()
