from qiskit import QuantumCircuit, QuantumRegister
from qiskit.circuit import Gate

# Use an explicit QuantumRegister named 'q' to ensure qubit label 'q_0:'
qr = QuantumRegister(1, 'q')
qc = QuantumCircuit(qr)

# Create an opaque U1-like gate so decompose() does not expand it into U3
u1_gate = Gate('U1', 1, [0.24])
qc.append(u1_gate, [qr[0]])

print(qc.decompose())

