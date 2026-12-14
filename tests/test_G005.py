import unittest
from activation_gradients import relu_derivative

class TestG005(unittest.TestCase):
    def test_vals(self):
        self.assertEqual(relu_derivative(3.0), 1.0)
        self.assertEqual(relu_derivative(-1.0), 0.0)

if __name__ == "__main__":
    unittest.main()
