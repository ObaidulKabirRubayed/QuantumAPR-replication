from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

# Create an EfficientSU2 circuit with 1 qubit
circuit = EfficientSU2(1)

# Define a symbolic parameter and set it as the global phase
x = Parameter("x")
circuit.global_phase = x

# The circuit now contains the symbolic parameter `x` in its parameter view,
# and the global phase is still the symbolic expression `x`.
print(circuit.parameters)   # -> ParameterView([... , Parameter(x), ...])
print(circuit.global_phase) # -> x

# NOTE: Do NOT bind `x` to a numeric value here, otherwise it will be removed
# from the parameter view and the global phase will become a concrete float.
# If you need to bind other parameters, do so with a separate dictionary that
# does not include `x`.

