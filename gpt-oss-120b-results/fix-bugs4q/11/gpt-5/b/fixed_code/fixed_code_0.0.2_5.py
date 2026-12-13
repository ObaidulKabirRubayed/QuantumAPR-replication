from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

# Create an EfficientSU2 circuit with a single qubit
circuit = EfficientSU2(1)

# Define a symbolic parameter 'x' and set it as the global phase.
# Do NOT assign a concrete numeric value; we want the parameter to remain symbolic.
x = Parameter("x")
circuit.global_phase = x

# The circuit should now list 'x' among its parameters and keep the global phase symbolic.
print(circuit.parameters)
print(circuit.global_phase)

