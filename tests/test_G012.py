import math, unittest
from schedulers import exponential_decay

class TestG012(unittest.TestCase):
    def test_decay(self):
        self.assertAlmostEqual(exponential_decay(0.1, 0.5, 2), 0.1 * math.exp(-1.0), places=6)

if __name__ == "__main__":
    unittest.main()
