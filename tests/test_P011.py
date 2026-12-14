import unittest
from feature_selection import VarianceThreshold

class TestP011(unittest.TestCase):
    def test_drop_constant(self):
        X = [[1.0, 5.0, 2.0], [2.0, 5.0, 4.0], [3.0, 5.0, 6.0]]
        res = VarianceThreshold(0.0).fit_transform(X)
        self.assertEqual(res, [[1.0, 2.0], [2.0, 4.0], [3.0, 6.0]])

if __name__ == "__main__":
    unittest.main()
