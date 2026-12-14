import unittest
from statistics import calculate_percentile

class TestM008(unittest.TestCase):
    def test_quartiles(self):
        data = [10.0, 20.0, 30.0, 40.0, 50.0]
        self.assertAlmostEqual(calculate_percentile(data, 0), 10.0, places=6)
        self.assertAlmostEqual(calculate_percentile(data, 50), 30.0, places=6)
        self.assertAlmostEqual(calculate_percentile(data, 25), 20.0, places=6)
        self.assertAlmostEqual(calculate_percentile(data, 100), 50.0, places=6)
    def test_invalid_q(self):
        with self.assertRaises(ValueError):
            calculate_percentile([1.0, 2.0], 150)

if __name__ == "__main__":
    unittest.main()
