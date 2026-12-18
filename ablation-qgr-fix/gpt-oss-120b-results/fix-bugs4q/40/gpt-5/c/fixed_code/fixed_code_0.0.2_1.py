from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare the desired initial state:
# qubit 0 in |0> (default) and qubit 1 in |1>
qc.x(1)  # flip the second qubit to |1>

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control = qubit 0, target = qubit 1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Simulate the circuit using the unitary simulator
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc, backend=backend)
result = backend.run(qobj).result()
unitary = result.get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

