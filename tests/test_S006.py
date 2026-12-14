import unittest
from statistics import calculate_z_scores

class TestS006(unittest.TestCase):
    def test_z(self):
        zs = calculate_z_scores([2.0, 4.0, 6.0])
        self.assertAlmostEqual(zs[1], 0.0, places=6)
        self.assertAlmostEqual(zs[0], -zs[2], places=6)

if __name__ == "__main__":
    unittest.main()
