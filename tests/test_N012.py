import unittest, numpy as np
from trainer import train_model

class SimpleLinear:
    def __init__(self): self.w = np.array([0.0])
    def forward(self, X):
        self.X = X
        return X @ self.w
    def backward(self, g):
        self.dw = self.X.T @ g
    def update(self, lr):
        self.w -= lr * self.dw

class TestN012(unittest.TestCase):
    def test_loss_decreases(self):
        X = np.array([[1.0], [2.0], [3.0]])
        y = np.array([2.0, 4.0, 6.0])
        hist = train_model(
            SimpleLinear(), X, y,
            lambda yt, yp: float(np.mean((yt - yp) ** 2)),
            lambda yt, yp: 2.0 * (yp - yt) / len(yt),
            lr=0.05, epochs=50
        )
        self.assertEqual(len(hist), 50)
        self.assertTrue(hist[-1] < hist[0])

if __name__ == "__main__":
    unittest.main()
