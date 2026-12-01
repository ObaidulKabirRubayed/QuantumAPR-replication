from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build a 3-qubit operator where qubit 2 controls Z-rotations on qubits 0 and 1
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# Embed the 3-qubit operator into a 4-qubit circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Map operator qubits [0, 1, 2] -> [reg_b[0], reg_b[1], qae[0]]
# so the control (op qubit 2) becomes qae[0],
# and the targets (op qubits 0,1) become reg_b[0], reg_b[1]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

