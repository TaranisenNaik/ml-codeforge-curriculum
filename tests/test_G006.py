import unittest
from optimizers import gradient_descent_step

class TestG006(unittest.TestCase):
    def test_step(self):
        res = gradient_descent_step([1.0, 2.0], [0.5, -1.0], 0.1)
        self.assertAlmostEqual(res[0], 0.95, places=6)
        self.assertAlmostEqual(res[1], 2.1, places=6)

if __name__ == "__main__":
    unittest.main()
