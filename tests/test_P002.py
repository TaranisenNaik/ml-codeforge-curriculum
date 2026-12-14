import unittest
from scalers import MinMaxScaler

class TestP002(unittest.TestCase):
    def test_scale(self):
        res = MinMaxScaler().fit_transform([10.0, 20.0, 30.0])
        for a, b in zip(res, [0.0, 0.5, 1.0]):
            self.assertAlmostEqual(a, b, places=6)

if __name__ == "__main__":
    unittest.main()
