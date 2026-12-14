import numpy as np
import unittest

def test_create_anti_hermitian_matrix(self):
    # Create a random Hermitian matrix
    dim = 16
    H = np.random.randn(dim, dim) + 1j * np.random.randn(dim, dim)
    H = (H + H.conj().T) / 2

    # Create an anti-hermitian matrix
    A = -H + H.T

    # Check if the matrix is anti-hermitian
    self.assertTrue(np.allclose(A + A.conj().T, np.zeros_like(A)))

    # Test with a zero matrix
    zero_matrix = np.zeros((dim, dim))
    self.assertTrue(np.allclose(zero_matrix + zero_matrix.conj().T, np.zeros_like(zero_matrix)))

    # Test with an identity matrix
    identity_matrix = np.eye(dim)
    self.assertTrue(np.allclose(identity_matrix + identity_matrix.conj().T, np.zeros_like(identity_matrix)))

    # Test with a diagonal matrix
    diagonal_matrix = np.diag(np.random.randn(dim))
    self.assertTrue(np.allclose(diagonal_matrix + diagonal_matrix.conj().T, np.zeros_like(diagonal_matrix)))

    # Test with a matrix of ones
    ones_matrix = np.ones((dim, dim))
    self.assertTrue(np.allclose(ones_matrix + ones_matrix.conj().T, np.zeros_like(ones_matrix)))

    # Test with a matrix of complex numbers with the same magnitude
    complex_matrix = np.random.randn(dim, dim) + 1j * np.random.randn(dim, dim)
    complex_matrix = complex_matrix / np.abs(complex_matrix)
    self.assertTrue(np.allclose(complex_matrix + complex_matrix.conj().T, np.zeros_like(complex_matrix)))

    # Test with a matrix of complex numbers with different magnitudes
    complex_matrix = np.random.randn(dim, dim) + 1j * np.random.randn(dim, dim)
    complex_matrix = complex_matrix * np.random.rand(dim, dim)
    self.assertTrue(np.allclose(complex_matrix + complex_matrix.conj().T, np.zeros_like(complex_matrix)))

if __name__ == '__main__':
    unittest.main()

