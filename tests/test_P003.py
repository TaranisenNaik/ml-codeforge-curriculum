import unittest
from scalers import StandardScaler

class TestP003(unittest.TestCase):
    def test_std(self):
        res = StandardScaler().fit_transform([2.0, 4.0, 6.0])
        self.assertAlmostEqual(res[1], 0.0, places=6)
        self.assertAlmostEqual(res[0], -res[2], places=6)

if __name__ == "__main__":
    unittest.main()
