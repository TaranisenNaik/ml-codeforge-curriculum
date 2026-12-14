import unittest
from encoders import OneHotEncoder

class TestP005(unittest.TestCase):
    def test_encode(self):
        res = OneHotEncoder().fit_transform(["cat", "dog", "cat"])
        self.assertEqual(res, [[1, 0], [0, 1], [1, 0]])

if __name__ == "__main__":
    unittest.main()
