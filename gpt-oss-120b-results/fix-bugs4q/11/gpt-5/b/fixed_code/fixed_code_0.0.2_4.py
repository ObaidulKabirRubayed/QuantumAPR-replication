from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Keep the parameter symbolic; do not bind it to a numeric value.
# This ensures that `circuit.parameters` includes the Parameter `x`
# and that `circuit.global_phase` remains the symbolic Parameter.
print(circuit.parameters)
print(circuit.global_phase)

