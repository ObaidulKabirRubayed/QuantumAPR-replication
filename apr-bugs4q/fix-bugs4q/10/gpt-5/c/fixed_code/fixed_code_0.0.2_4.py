from qiskit import QuantumCircuit, QuantumRegister
from qiskit.circuit import Gate

# Use an explicit QuantumRegister to ensure the wire label is 'q_0:'
q = QuantumRegister(1, 'q')
qc = QuantumCircuit(q)

# Append a primitive gate named 'U1' without a decomposition definition,
# so decompose() won't turn it into U3.
u1_gate = Gate(name='U1', num_qubits=1, params=[0.24])
qc.append(u1_gate, [q[0]])

print(qc.decompose())

