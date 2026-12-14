import unittest
from optimizers import create_mini_batches

class TestG008(unittest.TestCase):
    def test_batches(self):
        batches = list(create_mini_batches([1, 2, 3, 4, 5], [10, 20, 30, 40, 50], batch_size=2, shuffle=False))
        self.assertEqual(len(batches), 3)
        self.assertEqual([len(b[0]) for b in batches], [2, 2, 1])

if __name__ == "__main__":
    unittest.main()
