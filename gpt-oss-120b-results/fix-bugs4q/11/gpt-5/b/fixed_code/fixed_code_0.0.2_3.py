from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Removed the in‑place parameter assignment that replaced the symbolic
# global phase with a concrete value.
print(circuit.parameters)
print(circuit.global_phase)

