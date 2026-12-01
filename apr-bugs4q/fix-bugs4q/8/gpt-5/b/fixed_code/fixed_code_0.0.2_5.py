from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build the 3-qubit operator with q0 as the control and q1, q2 as targets
circ = QuantumCircuit(3)
circ.crz(pi/2, 0, 1)
circ.crz(pi/4, 0, 2)
U = Operator(circ)

# Map to the 4-qubit circuit so that qae[0] is the control and b[0], b[1] are targets
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

