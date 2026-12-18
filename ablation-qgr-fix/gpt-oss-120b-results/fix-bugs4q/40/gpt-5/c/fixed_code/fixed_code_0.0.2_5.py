from qiskit import QuantumCircuit, Aer
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ (default) and the second qubit to |1⟩
# The first qubit is already in |0⟩, so we only need to flip the second qubit.
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT with the first qubit as control and the second as target
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Get the unitary matrix from the unitary simulator
backend = Aer.get_backend('unitary_simulator')
result = backend.run(qc).result()
unitary = result.get_unitary()

# Display the unitary matrix as LaTeX
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

