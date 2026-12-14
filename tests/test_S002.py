import unittest
from distributions import binomial_pmf

class TestS002(unittest.TestCase):
    def test_pmf(self):
        self.assertAlmostEqual(binomial_pmf(2, 4, 0.5), 0.375, places=6)
        self.assertAlmostEqual(binomial_pmf(0, 3, 0.2), 0.512, places=6)

if __name__ == "__main__":
    unittest.main()
