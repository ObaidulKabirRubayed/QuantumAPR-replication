import unittest
from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2


class Test(unittest.TestCase):
    def test_f11(self):

        circuit = EfficientSU2(1)
        x = Parameter("x")
        circuit.global_phase = x
        # Do not bind parameters in-place; create a new circuit instead so the original keeps Parameter(x).
        _ = circuit.assign_parameters({x: 0.001}, inplace=False)
        print(circuit.parameters)
        print(circuit.global_phase)

        self.assertEqual(str(circuit.global_phase), 'x')


if __name__ == '__main__':
    unittest.main(argv=[''])
