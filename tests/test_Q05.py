import unittest
from matrix_ops import matrix_multiply


class TestQ05MatMul(unittest.TestCase):
    def test_square(self):
        self.assertEqual(
            matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]),
            [[19, 22], [43, 50]],
        )

    def test_rectangular(self):
        self.assertEqual(
            matrix_multiply([[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]]),
            [[58, 64], [139, 154]],
        )

    def test_shape_mismatch_raises(self):
        with self.assertRaises(ValueError):
            matrix_multiply([[1, 2]], [[1, 2]])


if __name__ == "__main__":
    unittest.main()
