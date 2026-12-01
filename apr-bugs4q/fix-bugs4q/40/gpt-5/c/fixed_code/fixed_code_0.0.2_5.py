from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |0> on qubit 0 and |1> on qubit 1.
# The default initial state is |00>, so apply X to qubit 1 to get |01>.
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# display(qc.draw()) 
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
# Pass the circuit to get_unitary to avoid ambiguity when multiple experiments exist
unitary = usim.run(qobj).result().get_unitary(qc)
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

