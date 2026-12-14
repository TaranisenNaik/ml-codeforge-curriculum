import unittest
from activation_gradients import sigmoid_derivative

class TestG004(unittest.TestCase):
    def test_zero(self):
        self.assertAlmostEqual(sigmoid_derivative(0.0), 0.25, places=6)

if __name__ == "__main__":
    unittest.main()
