from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Removed the parameter binding that converted the symbolic global phase to a numeric value.
# This keeps the parameter `x` in the circuit's ParameterView and retains `x` as the
# global phase expression as expected.

print(circuit.parameters)
print(circuit.global_phase)

