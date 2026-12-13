from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x
circuit.assign_parameters({x: 0.001}, inplace=True)
circuit.append(Parameter(x), circuit.qubits)
print(circuit.parameters)
print(circuit.global_phase)

