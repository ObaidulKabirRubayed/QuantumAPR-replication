import unittest
from qiskit import QuantumCircuit
from buggy_13 import main

class Test(unittest.TestCase):

        
    def test_b13(self):
        with self.assertRaises(Exception):
            main()
        # try:
        #     main()
        # except Exception as e:
        #     #self.assertEqual(type(e), TypeError)
        #     print('Reason:', e)
        # else:
        #     self.fail('Error not raised')

if __name__ == '__main__':
    unittest.main(argv=[''])
