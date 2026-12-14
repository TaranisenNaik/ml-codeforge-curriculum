import math
import unittest
from activations import sigmoid


class TestQ10Sigmoid(unittest.TestCase):
    def test_scalar_zero(self):
        self.assertAlmostEqual(sigmoid(0.0), 0.5, places=6)

    def test_list_input(self):
        res = sigmoid([-1.0, 0.0, 1.0])
        expected = [1 / (1 + math.exp(1)), 0.5, 1 / (1 + math.exp(-1))]
        for got, exp in zip(res, expected):
            self.assertAlmostEqual(got, exp, places=6)

    def test_numerical_stability(self):
        self.assertAlmostEqual(sigmoid(1000.0), 1.0, places=6)
        self.assertAlmostEqual(sigmoid(-1000.0), 0.0, places=6)


if __name__ == "__main__":
    unittest.main()
