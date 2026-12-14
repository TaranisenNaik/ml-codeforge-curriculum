import unittest
from feature_engineering import polynomial_features

class TestP010(unittest.TestCase):
    def test_deg2(self):
        res = polynomial_features([[2.0, 3.0]], degree=2, include_bias=True)
        self.assertEqual(res, [[1.0, 2.0, 3.0, 4.0, 6.0, 9.0]])

if __name__ == "__main__":
    unittest.main()
