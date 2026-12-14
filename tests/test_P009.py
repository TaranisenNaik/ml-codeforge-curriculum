import unittest
from data_split import shuffle_dataset

class TestP009(unittest.TestCase):
    def test_alignment(self):
        X = [1, 2, 3, 4, 5]
        y = [10, 20, 30, 40, 50]
        Xs, ys = shuffle_dataset(X, y, random_state=7)
        for xi, yi in zip(Xs, ys):
            self.assertEqual(yi, xi * 10)
        self.assertEqual(sorted(Xs), X)

if __name__ == "__main__":
    unittest.main()
