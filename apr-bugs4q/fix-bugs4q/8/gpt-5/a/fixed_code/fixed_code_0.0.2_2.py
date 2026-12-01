from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build the 3-qubit unitary: control is qubit 2, targets are 0 and 1
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# Build a 4-qubit circuit and append the 3-qubit operator to a subset
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# IMPORTANT: map the operator's qubit order [0, 1, 2] to [reg_b[0], reg_b[1], qae[0]]
# so that the original control (index 2) becomes qae[0], and targets (0,1) map to reg_b[0], reg_b[1]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

