from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)  # control on qubit-2, target qubit-0
circ.crz(pi/4, 2, 1)  # control on qubit-2, target qubit-1
U = Operator(circ)

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Map circ's qubits [0,1,2] -> [reg_b[0], reg_b[1], qae[0]]
# so the control (circ qubit-2) becomes qae[0], and targets become reg_b[0], reg_b[1]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

