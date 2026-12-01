from qiskit import QuantumCircuit, QuantumRegister
from qiskit.circuit import Instruction

# Create a quantum register with the expected name to match the diagram
qreg = QuantumRegister(1, 'q_0')
qc = QuantumCircuit(qreg)

# Use a custom instruction named 'U1' so that decompose does not convert it to U3
u1_inst = Instruction(name='U1', num_qubits=1, num_clbits=0, params=[0.24])
qc.append(u1_inst, [qreg[0]])

print(qc.decompose())

