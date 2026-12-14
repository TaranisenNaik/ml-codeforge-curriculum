import unittest, numpy as np
from rnn import SimpleRNN

class TestD009(unittest.TestCase):
    def test_rnn(self):
        rnn = SimpleRNN(4, 6, seed=0)
        hs, h_last = rnn.forward(np.ones((5, 4)))
        self.assertEqual(hs.shape, (5, 6))
        self.assertEqual(h_last.shape, (6,))
        np.testing.assert_allclose(hs[-1], h_last)

if __name__ == "__main__":
    unittest.main()
