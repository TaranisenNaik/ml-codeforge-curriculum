import unittest
from activations import relu

class TestA002(unittest.TestCase):
    def test_scalar(self):
        self.assertEqual(relu(-3.0), 0.0)
        self.assertEqual(relu(4.0), 4.0)

if __name__ == "__main__":
    unittest.main()
