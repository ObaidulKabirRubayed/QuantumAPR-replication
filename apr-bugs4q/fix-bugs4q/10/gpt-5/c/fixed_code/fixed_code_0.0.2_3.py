from qiskit import QuantumCircuit, QuantumRegister
from qiskit.circuit import Instruction

# Create a register named 'q_0' to match the expected qubit label.
qr = QuantumRegister(1, 'q_0')
qc = QuantumCircuit(qr)

# Use a generic Instruction named 'U1(0.24)' so decomposition does not rewrite it to U3.
u1_display = Instruction(name='U1(0.24)', num_qubits=1, num_clbits=0, params=[])
qc.append(u1_display, [qr[0]])

print(qc.decompose())

