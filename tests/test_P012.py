import unittest
from pipeline import Pipeline
from scalers import MinMaxScaler

class TestP012(unittest.TestCase):
    def test_chain(self):
        pipe = Pipeline([("minmax", MinMaxScaler())])
        res = pipe.fit_transform([0.0, 5.0, 10.0])
        for a, b in zip(res, [0.0, 0.5, 1.0]):
            self.assertAlmostEqual(a, b, places=6)

if __name__ == "__main__":
    unittest.main()
