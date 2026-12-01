import unittest
from qiskit import *
from buggy_10 import main


class Test(unittest.TestCase):
    def test_b10(self):

        # qc = QuantumCircuit(1)
        # qc.u1(0.24,0)
        # print(qc.decompose())
        qc = main()

        self.assertNotEqual(
            str(qc.decompose()), '   ┌──────────┐\nq: ┤ U1(0.24) ├\n   └──────────┘')


if __name__ == '__main__':
    unittest.main(argv=[''])
