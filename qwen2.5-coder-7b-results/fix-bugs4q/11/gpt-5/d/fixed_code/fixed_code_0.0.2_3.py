from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import EfficientSU2
circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x
circuit.assign_parameters({x: 0.001}, inplace=True)
circuit.append(x, [0])  # Add this line to include x in the circuit parameters
print(circuit.parameters)
print(circuit.global_phase)

