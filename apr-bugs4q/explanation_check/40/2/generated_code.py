from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the first qubit to |0> (default) and the second qubit to |1> using a unitary gate
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT, control = qubit 0, target = qubit 1
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Compute the unitary of the circuit
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
result = usim.run(qobj).result()
unitary = result.get_unitary(0)  # explicitly select the (only) experiment
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

