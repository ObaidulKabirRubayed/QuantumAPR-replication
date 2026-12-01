import unittest
from qiskit import *
from buggy_18 import main
class Test(unittest.TestCase):

    
    def test_b18(self):
        with self.assertRaises(Exception):
            main()
        # try:
        #     if __name__ == "__main__":
        #         backend = Aer.get_backend('statevector_simulator')
        #         qc = QuantumCircuit(2, 2)
        #         qc = QuantumCircuit(2, 2)
        #         qc.h(0)
        #         qc.cx(0, 1)
        #         qc.measure([0,1], [0,1])
        #         result = execute(qc, backend, 100).result()
        #         print(result.get_counts(qc))
        # except TypeError as e:
        #     self.assertEqual(type(e), TypeError)
           
        # else:
        #     self.fail('TypeError not raised')

if __name__ == '__main__':
    unittest.main(argv=[''])
