from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initialise the first qubit to |0⟩ and the second qubit to |1⟩
# (reset to |0⟩ then apply an X gate on qubit 1)
qc.reset([0, 1])
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control = qubit 0, target = qubit 1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Run the circuit on the unitary simulator
backend = Aer.get_backend('unitary_simulator')
result = backend.run(qc).result()
unitary = result.get_unitary()

# Visualise the unitary matrix in LaTeX format
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

