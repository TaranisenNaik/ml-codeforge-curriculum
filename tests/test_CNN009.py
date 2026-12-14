import unittest, numpy as np
from cnn import SimpleCNN

class TestCNN009(unittest.TestCase):
    def test_forward_shape(self):
        model = SimpleCNN((8, 8), num_classes=4, kernel_size=3, seed=42)
        logits = model.forward(np.ones((8, 8)))
        self.assertEqual(logits.shape, (4,))

if __name__ == "__main__":
    unittest.main()
