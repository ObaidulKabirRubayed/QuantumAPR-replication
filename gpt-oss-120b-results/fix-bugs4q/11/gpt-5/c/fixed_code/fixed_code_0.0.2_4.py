from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# The parameter should remain symbolic; do not assign it a concrete numerical value.
# circuit.assign_parameters({x: 0.001}, inplace=True)  # Removed to keep x as a Parameter

print(circuit.parameters)
print(circuit.global_phase)

