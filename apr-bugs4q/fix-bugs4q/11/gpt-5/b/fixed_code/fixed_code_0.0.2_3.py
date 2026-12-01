from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Do not modify the circuit in-place so that 'x' remains a parameter in the circuit
# and the global phase stays symbolic.
circuit.assign_parameters({x: 0.001})  # default inplace=False; returned circuit is ignored

print(circuit.parameters)
print(circuit.global_phase)

