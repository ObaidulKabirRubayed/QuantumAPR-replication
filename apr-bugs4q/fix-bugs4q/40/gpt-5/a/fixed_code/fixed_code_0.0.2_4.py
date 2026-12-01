from qiskit import Aer, QuantumCircuit, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare initial state |0⟩ on qubit 0 and |1⟩ on qubit 1.
# The default initial state is |00⟩, so apply X to qubit 1 to get |01⟩.
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT where control is qubit 0 and target is qubit 1
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Display the unitary of the circuit
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

