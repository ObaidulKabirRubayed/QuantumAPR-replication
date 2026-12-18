from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ and the second qubit to |1⟩
# initialize expects a statevector and the qubit(s) it should be applied to.
qc.initialize([1, 0], 0)  # |0⟩ on qubit 0
qc.initialize([0, 1], 1)  # |1⟩ on qubit 1

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Run the circuit on the unitary simulator and display the unitary matrix
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

