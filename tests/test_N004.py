import unittest
from initialization import random_normal_init

class TestN004(unittest.TestCase):
    def test_shape(self):
        W = random_normal_init((10, 20), scale=0.05, seed=42)
        self.assertEqual(W.shape, (10, 20))

if __name__ == "__main__":
    unittest.main()
