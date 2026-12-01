from qiskit import QuantumCircuit, QuantumRegister
from qiskit.circuit import Gate

# Use a QuantumRegister to ensure the wire label appears as 'q_0:'
qr = QuantumRegister(1, 'q')
qc = QuantumCircuit(qr)

# Create a custom single-qubit gate named 'U1' with parameter 0.24.
# This gate has no decomposition, so qc.decompose() will keep it as 'U1(0.24)'
u1_gate = Gate(name='U1', num_qubits=1, params=[0.24])
qc.append(u1_gate, [qr[0]])

print(qc.decompose())

