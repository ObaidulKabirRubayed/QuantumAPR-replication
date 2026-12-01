import unittest
from qiskit import Aer, QuantumCircuit

from qiskit.opflow import CircuitSampler, StateFn, Z, Y, I
from qiskit.utils import QuantumInstance
from qiskit.opflow.expectations import PauliExpectation
from buggy_14 import main


class Test(unittest.TestCase):
    def test_f14(self):
        exp_val_eval = main()
        # state = QuantumCircuit(2)

        # state.h(1)
        # state.sdg(1)
        # state.cz(0, 1)
        # state.h(1)
        # print(state)

        # obs = (Z ^ I) - 1j * (Y ^ I)
        # exp_val = ~StateFn(obs) @ StateFn(state)

        # print(exp_val)

        # print('Eval ', exp_val.eval())  # = 0+1j
        # print('Qasm ', CircuitSampler(QuantumInstance(Aer.get_backend('qasm_simulator'),
        #                                shots=100000)).convert(exp_val).eval())  # = 0 (up to shot noise)

        self.assertNotEqual(str(exp_val_eval), '(-2.4e-16+0.999999999999999j)')


if __name__ == '__main__':
    unittest.main(argv=[''])
