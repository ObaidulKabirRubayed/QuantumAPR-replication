import numpy as np
import unittest

class TestUniverse(unittest.TestCase):
    def test_b8(self):
        # Create a 16x16 matrix of complex numbers
        uni = np.random.rand(16, 16) + 1j * np.random.rand(16, 16)
        
        # Custom rounding function
        def custom_round(c):
            return complex(round(c.real, 1), round(c.imag, 1))
        
        # Apply custom rounding to the matrix
        rounded_data = np.vectorize(custom_round)(uni)
        
        # Convert the rounded data to a string
        rounded_str = str(rounded_data)
        
        # Expected string representation
        expected_str = '[[1.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.4-0.9j 0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  1.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.4-0.9j 0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  1.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.9+0.4j 0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  1.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.9+0.4j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  1.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  1.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.4+0.9j 0.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  1.+0.j  0.+0.j\n  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.+0.j  0.4+0.9j]]'
        
        # Assert that the rounded string matches the expected string
        self.assertEqual(rounded_str, expected_str)

if __name__ == '__main__':
    unittest.main()

