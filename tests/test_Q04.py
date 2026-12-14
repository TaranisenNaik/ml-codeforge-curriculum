import unittest
from matrix_ops import matrix_transpose


class TestQ04Transpose(unittest.TestCase):
    def test_rectangular(self):
        self.assertEqual(
            matrix_transpose([[1, 2, 3], [4, 5, 6]]),
            [[1, 4], [2, 5], [3, 6]],
        )

    def test_square(self):
        self.assertEqual(
            matrix_transpose([[1, 2], [3, 4]]),
            [[1, 3], [2, 4]],
        )

    def test_empty(self):
        self.assertEqual(matrix_transpose([]), [])


if __name__ == "__main__":
    unittest.main()
