import math, unittest
from distributions import normal_pdf

class TestS004(unittest.TestCase):
    def test_peak(self):
        self.assertAlmostEqual(normal_pdf(0.0, 0.0, 1.0), 1.0 / math.sqrt(2 * math.pi), places=6)

if __name__ == "__main__":
    unittest.main()
