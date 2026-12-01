from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Do not modify the circuit in place; create a bound copy instead (and ignore it)
circuit.assign_parameters({x: 0.001})

print(circuit.parameters)
print(circuit.global_phase)

