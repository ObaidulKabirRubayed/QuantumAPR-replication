from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# The parameter should remain unbound so it appears in the circuit's
# ParameterView. Therefore we do NOT assign a concrete value to it.
# circuit.assign_parameters({x: 0.001}, inplace=True)

print(circuit.parameters)
print(circuit.global_phase)

