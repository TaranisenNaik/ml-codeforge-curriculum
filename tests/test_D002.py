import unittest, numpy as np
from positional_encoding import sinusoidal_positional_encoding

class TestD002(unittest.TestCase):
    def test_pe(self):
        pe = sinusoidal_positional_encoding(5, 8)
        self.assertEqual(pe.shape, (5, 8))
        self.assertAlmostEqual(float(pe[0, 0]), 0.0, places=6)
        self.assertAlmostEqual(float(pe[0, 1]), 1.0, places=6)

if __name__ == "__main__":
    unittest.main()
