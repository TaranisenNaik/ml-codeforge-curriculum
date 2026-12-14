import unittest, numpy as np
from gru import GRUCell

class TestD011(unittest.TestCase):
    def test_step(self):
        cell = GRUCell(4, 6, seed=0)
        h = cell.forward(np.ones(4), np.zeros(6))
        self.assertEqual(h.shape, (6,))

if __name__ == "__main__":
    unittest.main()
