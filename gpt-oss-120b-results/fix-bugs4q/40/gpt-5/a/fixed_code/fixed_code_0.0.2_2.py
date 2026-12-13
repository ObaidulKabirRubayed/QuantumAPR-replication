from qiskit import Aer, QuantumCircuit, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initialise the first qubit to |0⟩ (default) and the second qubit to |1⟩
qc.reset(0)          # ensure qubit 0 is |0⟩
qc.reset(1)          # ensure qubit 1 is |0⟩
qc.x(1)              # flip qubit 1 to |1⟩

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator (control=0, target=1)
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Compute the unitary matrix of the circuit
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = backend.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

