from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set qubit 0 to |0⟩ and qubit 1 to |1⟩
qc.reset(0)          # ensures qubit 0 is in the ground state |0⟩
qc.x(1)              # flips qubit 1 to the excited state |1⟩

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the control qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Run the unitary simulator
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = backend.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

