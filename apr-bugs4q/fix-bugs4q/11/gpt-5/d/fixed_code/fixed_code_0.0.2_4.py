from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Do not bind parameters in-place; keep 'x' as a parameter of the circuit.
# This preserves Parameter(x) in circuit.parameters and keeps global_phase symbolic.
circuit.assign_parameters({x: 0.001}, inplace=False)

print(circuit.parameters)
print(circuit.global_phase)

