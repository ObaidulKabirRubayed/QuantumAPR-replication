from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)
x = Parameter("x")
circuit.global_phase = x

# Print before binding so 'x' remains a free parameter and appears in the view
print(circuit.parameters)
print(circuit.global_phase)

# If needed, bind later (preferably not in-place to keep the original symbolic circuit)
# bound_circuit = circuit.assign_parameters({x: 0.001}, inplace=False)

