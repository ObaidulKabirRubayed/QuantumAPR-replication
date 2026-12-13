from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

# Create a 1‑qubit EfficientSU2 ansatz
circuit = EfficientSU2(1)

# Define a symbolic parameter
x = Parameter("x")

# Set the global phase to the symbolic parameter (do NOT bind it yet)
circuit.global_phase = x

# The circuit now contains the parameter x in its parameter view
print(circuit.parameters)      # Expected: ParameterView([Parameter(x), ParameterVectorElement(θ[0]), ...])
print(circuit.global_phase)   # Expected: x

