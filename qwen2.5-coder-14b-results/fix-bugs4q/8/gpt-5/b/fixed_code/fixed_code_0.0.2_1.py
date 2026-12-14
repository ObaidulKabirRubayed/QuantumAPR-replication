class TestB8(unittest.TestCase):
    def test_b8(self):
        # Assuming uni is already defined and contains the data
        print("Original data:")
        print(uni.data)
        
        rounded_data = np.round(uni.data, 1)
        print("Rounded data:")
        print(rounded_data)
        
        rounded_str = str(rounded_data)
        expected_str = '[[1. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j ]\n [0. +0.j  0.4-0.9j 0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j\n  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j  0. +0.j ]\n ...]'  # Add the full expected string here
        
        self.assertEqual(rounded_str, expected_str)

