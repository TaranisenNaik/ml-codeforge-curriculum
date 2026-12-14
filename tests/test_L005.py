import math, unittest
from classification_losses import categorical_cross_entropy

class TestL005(unittest.TestCase):
    def test_basic(self):
        got = categorical_cross_entropy([[1, 0], [0, 1]], [[0.8, 0.2], [0.1, 0.9]])
        exp = -(math.log(0.8) + math.log(0.9)) / 2
        self.assertAlmostEqual(got, exp, places=5)

if __name__ == "__main__":
    unittest.main()
