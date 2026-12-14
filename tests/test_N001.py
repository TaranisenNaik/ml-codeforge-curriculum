import unittest
from neuron import Neuron

class TestN001(unittest.TestCase):
    def test_forward(self):
        n = Neuron([2.0, -1.0], 1.0, lambda z: max(0.0, z))
        self.assertAlmostEqual(n.forward([3.0, 4.0]), 3.0, places=6)

if __name__ == "__main__":
    unittest.main()
