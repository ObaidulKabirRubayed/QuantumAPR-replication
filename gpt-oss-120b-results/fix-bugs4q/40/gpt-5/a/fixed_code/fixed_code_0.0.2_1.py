from qiskit import *
from qiskit.visualization import *

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initialise the first qubit in |0⟩ and the second qubit in |1⟩
# The `initialize` method expects a statevector (list or numpy array) and the target qubit(s).
qc.initialize([1, 0], 0)  # |0⟩ on qubit 0
qc.initialize([0, 1], 1)  # |1⟩ on qubit 1
# Alternatively one could use:
# qc.reset(0)
# qc.reset(1)
# qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control = qubit 0, target = qubit 1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Get the unitary matrix of the circuit using the unitary simulator
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()

# Show the unitary as LaTeX (optional)
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

