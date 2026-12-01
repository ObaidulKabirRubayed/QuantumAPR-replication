from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info.operators import Operator

# Build a 3-qubit unitary where the control is the first qubit,
# and the targets are the second and third qubits.
circ = QuantumCircuit(3)
circ.crz(pi/2, 0, 1)
circ.crz(pi/4, 0, 2)
U = Operator(circ)

# Embed this 3-qubit unitary into a 4-qubit circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Map the operator's qubits [0,1,2] to [qae[0], reg_b[0], reg_b[1]]
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

