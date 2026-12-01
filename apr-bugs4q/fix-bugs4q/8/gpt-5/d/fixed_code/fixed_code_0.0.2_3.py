from qiskit import *
from math import pi
import numpy as np
from qiskit.quantum_info.operators import Operator

circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Operator expects qubits in little-endian order (q0 first).
# Map [q0, q1, q2] of the 3-qubit operator to [reg_b[1], reg_b[0], qae[0]]
# so that the control on qubit 2 in `circ` correctly maps to qae[0] here.
qc.append(U, [reg_b[1], reg_b[0], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

