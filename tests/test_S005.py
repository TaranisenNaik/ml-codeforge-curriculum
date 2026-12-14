import unittest
from probability import bayes_theorem

class TestS005(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(bayes_theorem(0.01, 0.9, 0.05), 0.18, places=6)
    def test_zero_evidence(self):
        with self.assertRaises(ValueError):
            bayes_theorem(0.5, 0.5, 0.0)

if __name__ == "__main__":
    unittest.main()
