from qiskit.circuit import Parameter
from qiskit.circuit.library import EfficientSU2

circuit = EfficientSU2(1)          # a parametrized 1‑qubit SU(2) circuit
x = Parameter("x")                 # define a new symbolic parameter
circuit.global_phase = x           # set the circuit's global phase to this parameter

# No assignment of a concrete value to `x` – we want it to stay symbolic
print(circuit.parameters)          # now includes `x` together with the θ‑parameters
print(circuit.global_phase)        # prints the symbolic parameter `x`

