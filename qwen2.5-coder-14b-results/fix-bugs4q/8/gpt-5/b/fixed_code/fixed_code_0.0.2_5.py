import numpy as np
from numpy.linalg import eigh

def generate_unitary_matrix():
    # Generate a random Hermitian matrix
    np.random.seed(0)  # For reproducibility
    H = np.random.randn(16, 16) + 1j * np.random.randn(16, 16)
    H = (H + H.conj().T) / 2  # Make it Hermitian

    # Diagonalize the Hermitian matrix to get the unitary matrix
    eigenvalues, eigenvectors = eigh(H)
    unitary_matrix = eigenvectors

    return unitary_matrix

def test_b8():
    uni = generate_unitary_matrix()
    rounded_data = np.round(uni, 1)
    actual_string = str(rounded_data)
    expected_string = '[[1. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0.4-0.9j 0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  1. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0.4-0.9j 0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  1. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0.9+0.4j 0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  1. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0.9+0.4j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  1. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j]]'

    assert actual_string == expected_string, f"Expected:\n{expected_string}\nGot:\n{actual_string}"

# Run the test
test_b8()

