from qiskit import *
from qiskit.visualization import *

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initialise the first qubit to |0⟩ and the second qubit to |1⟩
# initialise expects a state‑vector (list of amplitudes) and the target qubit(s)
qc.initialize([1, 0], 0)   # |0⟩ on qubit 0
qc.initialize([0, 1], 1)   # |1⟩ on qubit 1

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Get the unitary matrix from the unitary simulator and display it as LaTeX
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

