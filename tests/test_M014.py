import unittest
from distance import euclidean_distance

class TestM014(unittest.TestCase):
    def test_345(self):
        self.assertAlmostEqual(euclidean_distance([0.0, 0.0], [3.0, 4.0]), 5.0, places=6)
    def test_zero(self):
        self.assertAlmostEqual(euclidean_distance([1.0, 2.0], [1.0, 2.0]), 0.0, places=6)

if __name__ == "__main__":
    unittest.main()
