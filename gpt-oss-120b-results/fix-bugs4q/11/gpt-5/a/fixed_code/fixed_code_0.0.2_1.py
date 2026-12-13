from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

# Create a parameterized EfficientSU2 circuit
circuit = EfficientSU2(1)

# Define a new symbolic parameter and set it as the global phase
x = Parameter("x")
circuit.global_phase = x

# Do NOT bind the parameter to a concrete value; we want it to stay symbolic
# (the original code bound it, which removed it from the circuit's ParameterView).

# Display the parameters (should now include the new Parameter `x`)
print(circuit.parameters)

# The global phase remains the symbolic parameter `x`
print(circuit.global_phase)

