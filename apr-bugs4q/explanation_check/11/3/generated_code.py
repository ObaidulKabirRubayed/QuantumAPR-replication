from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Do not bind x in place; otherwise it will be replaced by a number and removed from parameters.
print(circuit.parameters)
print(circuit.global_phase)

