import unittest
from distributions import normal_cdf

class TestS003(unittest.TestCase):
    def test_standard(self):
        self.assertAlmostEqual(normal_cdf(0.0), 0.5, places=6)
        self.assertAlmostEqual(normal_cdf(1.959964), 0.975, places=4)

if __name__ == "__main__":
    unittest.main()
