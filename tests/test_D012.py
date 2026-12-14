import unittest
from decoding import beam_search

class TestD012(unittest.TestCase):
    def test_beam(self):
        beams = beam_search([[0.1, 0.9], [0.8, 0.2]], beam_width=2)
        self.assertEqual(len(beams), 2)
        self.assertEqual(beams[0][0], [1, 0])
        self.assertTrue(beams[0][1] > beams[1][1])

if __name__ == "__main__":
    unittest.main()
