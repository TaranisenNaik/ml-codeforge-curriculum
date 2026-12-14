import unittest
from activations import softmax

class TestA005(unittest.TestCase):
    def test_sum_one(self):
        p = softmax([1000.0, 1001.0, 1002.0])
        self.assertAlmostEqual(sum(p), 1.0, places=6)
        self.assertTrue(p[2] > p[1] > p[0])

if __name__ == "__main__":
    unittest.main()
