import unittest, numpy as np
from lstm import LSTMCell

class TestD010(unittest.TestCase):
    def test_step(self):
        cell = LSTMCell(4, 6, seed=0)
        h, c = cell.forward(np.ones(4), np.zeros(6), np.zeros(6))
        self.assertEqual(h.shape, (6,))
        self.assertEqual(c.shape, (6,))

if __name__ == "__main__":
    unittest.main()
