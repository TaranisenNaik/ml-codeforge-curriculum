import unittest
from scalers import RobustScaler

class TestP004(unittest.TestCase):
    def test_robust(self):
        res = RobustScaler().fit_transform([1.0, 2.0, 3.0, 4.0, 5.0])
        for a, b in zip(res, [-1.0, -0.5, 0.0, 0.5, 1.0]):
            self.assertAlmostEqual(a, b, places=6)

if __name__ == "__main__":
    unittest.main()
