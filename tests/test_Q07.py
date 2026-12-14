import unittest
from preprocessing import StandardScaler


class TestQ07StandardScaler(unittest.TestCase):
    def test_fit_transform(self):
        scaler = StandardScaler()
        res = scaler.fit_transform([2.0, 4.0, 6.0])
        expected = [-1.22474487, 0.0, 1.22474487]
        for got, exp in zip(res, expected):
            self.assertAlmostEqual(got, exp, places=5)

    def test_separate_transform(self):
        scaler = StandardScaler().fit([10.0, 20.0, 30.0])
        res = scaler.transform([20.0])
        self.assertAlmostEqual(res[0], 0.0, places=6)

    def test_zero_variance(self):
        scaler = StandardScaler()
        self.assertEqual(scaler.fit_transform([7.0, 7.0, 7.0]), [0.0, 0.0, 0.0])


if __name__ == "__main__":
    unittest.main()
