from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
# Assign the parameter to the global phase; this registers `x` in the circuit's parameters.
circuit.global_phase = x

# Do NOT bind `x` to a numerical value, otherwise it is removed from the parameter set
# and `global_phase` becomes a float. Keeping it unbound preserves the expected behavior.
print(circuit.parameters)
print(circuit.global_phase)

