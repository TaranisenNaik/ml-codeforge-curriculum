import unittest
from distributions import bernoulli_pmf

class TestS001(unittest.TestCase):
    def test_pmf(self):
        self.assertAlmostEqual(bernoulli_pmf(1, 0.7), 0.7, places=6)
        self.assertAlmostEqual(bernoulli_pmf(0, 0.7), 0.3, places=6)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            bernoulli_pmf(2, 0.5)

if __name__ == "__main__":
    unittest.main()
