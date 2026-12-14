import unittest
from data_split import k_fold_split

class TestP008(unittest.TestCase):
    def test_folds(self):
        folds = k_fold_split(10, k=5)
        self.assertEqual(len(folds), 5)
        seen_val = set()
        for tr, va in folds:
            self.assertEqual(len(tr) + len(va), 10)
            self.assertTrue(set(tr).isdisjoint(set(va)))
            seen_val.update(va)
        self.assertEqual(seen_val, set(range(10)))

if __name__ == "__main__":
    unittest.main()
