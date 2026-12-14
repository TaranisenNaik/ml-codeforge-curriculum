import unittest, numpy as np
from regularization import dropout_forward

class TestN007(unittest.TestCase):
    def test_eval_and_train(self):
        X = np.ones((100, 100))
        out_eval, _ = dropout_forward(X, p=0.5, training=False)
        np.testing.assert_allclose(out_eval, X)
        out_tr, mask = dropout_forward(X, p=0.5, training=True, seed=42)
        self.assertAlmostEqual(float(np.mean(out_tr)), 1.0, delta=0.1)

if __name__ == "__main__":
    unittest.main()
