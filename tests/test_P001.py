import unittest
from imputation import SimpleImputer

class TestP001(unittest.TestCase):
    def test_mean(self):
        X = [[1.0, None], [3.0, 4.0], [5.0, 6.0]]
        res = SimpleImputer(strategy="mean").fit_transform(X)
        self.assertAlmostEqual(res[0][1], 5.0, places=6)
    def test_constant(self):
        X = [[None, 2.0], [3.0, None]]
        res = SimpleImputer(strategy="constant", fill_value=-1.0).fit_transform(X)
        self.assertEqual(res, [[-1.0, 2.0], [3.0, -1.0]])

if __name__ == "__main__":
    unittest.main()
