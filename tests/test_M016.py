import unittest
from distance import cosine_similarity

class TestM016(unittest.TestCase):
    def test_orthogonal(self):
        self.assertAlmostEqual(cosine_similarity([1.0, 0.0], [0.0, 1.0]), 0.0, places=6)
    def test_parallel(self):
        self.assertAlmostEqual(cosine_similarity([2.0, 2.0], [5.0, 5.0]), 1.0, places=6)
    def test_zero_raises(self):
        with self.assertRaises(ValueError):
            cosine_similarity([0.0, 0.0], [1.0, 2.0])

if __name__ == "__main__":
    unittest.main()
