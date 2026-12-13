from qiskit import QuantumCircuit, Aer, execute
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initialise qubit 0 to |0⟩ (default) and qubit 1 to |1⟩
qc.reset([0, 1])   # start from |00⟩
qc.x(1)            # flip the second qubit → |01⟩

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
result = execute(qc, backend).result()
unitary = result.get_unitary()

# Display the unitary matrix as LaTeX
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

