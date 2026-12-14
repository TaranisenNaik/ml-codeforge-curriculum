import unittest
from distance import manhattan_distance

class TestM015(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(manhattan_distance([1.0, 2.0], [4.0, 6.0]), 7.0, places=6)

if __name__ == "__main__":
    unittest.main()
