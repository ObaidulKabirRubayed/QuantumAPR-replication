from qiskit import QuantumCircuit, Aer, execute, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ and set the state of the second qubit to |1⟩.
qc.initialize([1, 0], 0)
qc.initialize([0, 1], 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Display the circuit
qc.draw()

# Simulate the circuit
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
result = execute(qobj, usim).result()
unitary = result.get_unitary(qc)

# Convert and display the unitary matrix
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

