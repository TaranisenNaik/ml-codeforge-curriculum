import unittest
from encoders import LabelEncoder

class TestP006(unittest.TestCase):
    def test_roundtrip(self):
        le = LabelEncoder()
        ids = le.fit_transform(["b", "a", "c", "a"])
        self.assertEqual(ids, [1, 0, 2, 0])
        self.assertEqual(le.inverse_transform(ids), ["b", "a", "c", "a"])

if __name__ == "__main__":
    unittest.main()
