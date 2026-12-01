import unittest
from qiskit import *
from qiskit.circuit import QuantumCircuit, Gate


class Test(unittest.TestCase):
    def test_f10(self):

        qc = QuantumCircuit(1)
        # Use a native gate equivalent to U1 that doesn't decompose into U3
        qc.rz(0.24, 0)
        print(qc.decompose())

        self.assertEqual(
            str(qc), '   ┌──────────┐\nq: ┤ U1(0.24) ├\n   └──────────┘')


if __name__ == '__main__':
    unittest.main(argv=[''])
