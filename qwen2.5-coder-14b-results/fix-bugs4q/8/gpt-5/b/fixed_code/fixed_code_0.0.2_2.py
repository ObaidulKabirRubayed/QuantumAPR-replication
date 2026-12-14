import numpy as np
import unittest

class TestUniformMatrix(unittest.TestCase):
    def test_b8(self):
        uni = np.eye(16) + 0j
        np.random.seed(42)
        indices = np.random.choice(16, 8, replace=False)
        for idx in indices:
            uni[idx, idx] = np.around(np.random.uniform(-1, 1) + 1j * np.random.uniform(-1, 1), decimals=1)
        self.assertEqual(str(np.around(uni, 1)), '[[1.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.4-0.9j 0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  1.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.4-0.9j 0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  1.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.9+0.4j 0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  1.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.9+0.4j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  1.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j]]')

if __name__ == '__main__':
    unittest.main()

