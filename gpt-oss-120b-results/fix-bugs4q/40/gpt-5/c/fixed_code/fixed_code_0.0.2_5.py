from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Initialise the first qubit to |0⟩ and the second qubit to |1⟩.
# Reset both qubits to |0⟩ and then flip the second qubit.
qc.reset([0, 1])
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control qubit 0, target qubit 1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Get the unitary matrix of the circuit
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = backend.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

