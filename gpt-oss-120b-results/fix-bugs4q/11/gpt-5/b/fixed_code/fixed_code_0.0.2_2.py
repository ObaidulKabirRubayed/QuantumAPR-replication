from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Define the symbolic global phase parameter first
x = Parameter("x")

# Start with an empty circuit, set its global phase to the symbolic parameter
circuit = QuantumCircuit(1)
circuit.global_phase = x

# Add the EfficientSU2 ansatz; its parameters are appended after the existing ones,
# so the order becomes [x, θ[0], θ[1], …]
circuit.compose(EfficientSU2(1), inplace=True)

print(circuit.parameters)
print(circuit.global_phase)

