from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x  # Ensure global phase is a parameter
circuit.assign_parameters({x: 0.001}, inplace=True)  # Assign a value to the parameter

print(circuit.parameters)
print(circuit.global_phase)

