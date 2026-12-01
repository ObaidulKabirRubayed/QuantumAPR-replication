from qiskit import QuantumCircuit, QuantumRegister
from qiskit.circuit import Gate

# Use an explicit QuantumRegister to get the "q_0" label in the text drawer
q = QuantumRegister(1, 'q')
qc = QuantumCircuit(q)

# Create a custom single-qubit gate named "U1" with parameter 0.24.
# This gate has no decomposition definition, so decompose() will not turn it into U3.
u1_gate = Gate(name='U1', num_qubits=1, params=[0.24])
qc.append(u1_gate, [q[0]])

print(qc.decompose())

