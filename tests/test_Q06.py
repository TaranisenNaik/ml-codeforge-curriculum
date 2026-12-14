import unittest
from preprocessing import MinMaxScaler


class TestQ06MinMaxScaler(unittest.TestCase):
    def test_fit_transform(self):
        scaler = MinMaxScaler()
        res = scaler.fit_transform([10.0, 20.0, 30.0])
        for got, exp in zip(res, [0.0, 0.5, 1.0]):
            self.assertAlmostEqual(got, exp, places=6)

    def test_separate_fit_and_transform(self):
        scaler = MinMaxScaler().fit([0.0, 100.0])
        res = scaler.transform([25.0, 75.0])
        for got, exp in zip(res, [0.25, 0.75]):
            self.assertAlmostEqual(got, exp, places=6)

    def test_constant_data(self):
        scaler = MinMaxScaler()
        self.assertEqual(scaler.fit_transform([5.0, 5.0, 5.0]), [0.0, 0.0, 0.0])


if __name__ == "__main__":
    unittest.main()
