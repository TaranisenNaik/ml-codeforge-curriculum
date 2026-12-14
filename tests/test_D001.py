import unittest, numpy as np
from embeddings import Embedding

class TestD001(unittest.TestCase):
    def test_lookup(self):
        emb = Embedding(10, 4, seed=0)
        out = emb.forward([2, 5, 2])
        self.assertEqual(out.shape, (3, 4))
        np.testing.assert_allclose(out[0], out[2])

if __name__ == "__main__":
    unittest.main()
