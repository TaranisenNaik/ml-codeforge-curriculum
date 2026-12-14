import unittest
from numerical_gradients import numerical_derivative

class TestG001(unittest.TestCase):
    def test_quadratic(self):
        self.assertAlmostEqual(numerical_derivative(lambda x: x ** 2, 3.0), 6.0, places=5)

if __name__ == "__main__":
    unittest.main()
