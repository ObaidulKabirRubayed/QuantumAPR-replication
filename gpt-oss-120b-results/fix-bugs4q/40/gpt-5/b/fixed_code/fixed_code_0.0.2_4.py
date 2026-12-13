from qiskit import Aer, QuantumCircuit, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ and the second qubit to |1⟩
# The `initialize` method expects a statevector (list or numpy array) and the target qubit index.
qc.initialize([1, 0], 0)  # |0> on qubit 0
qc.initialize([0, 1], 1)  # |1> on qubit 1

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control = qubit 0, target = qubit 1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Run the circuit on the unitary simulator and obtain the unitary matrix
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
result = backend.run(qobj).result()
unitary = result.get_unitary()

# Display the unitary matrix in LaTeX format
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

