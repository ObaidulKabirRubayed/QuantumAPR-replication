from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |0> on qubit 0 and |1> on qubit 1 using only unitary gates
# By default all qubits start in |0>; apply X to qubit 1 to get |1>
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
# Explicitly select the circuit when retrieving the unitary
unitary = usim.run(qobj).result().get_unitary(qc)
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

