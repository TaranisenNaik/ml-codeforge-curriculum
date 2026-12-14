import unittest, numpy as np
from transformer import TransformerEncoderBlock

class TestD008(unittest.TestCase):
    def test_block(self):
        blk = TransformerEncoderBlock(d_model=8, num_heads=2, d_ff=16, seed=42)
        X = np.random.default_rng(0).normal(size=(4, 8))
        out = blk.forward(X)
        self.assertEqual(out.shape, (4, 8))

if __name__ == "__main__":
    unittest.main()
