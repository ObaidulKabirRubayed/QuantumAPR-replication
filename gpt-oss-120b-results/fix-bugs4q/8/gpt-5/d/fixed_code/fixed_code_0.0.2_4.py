from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build the 3‑qubit unitary where the first qubit is the control
circ = QuantumCircuit(3)
circ.crz(pi/2, 0, 1)   # control = qubit 0, target = qubit 1
circ.crz(pi/4, 0, 2)   # control = qubit 0, target = qubit 2
U = Operator(circ)

# Larger circuit (4 qubits) where the control is qae[0] and the targets are reg_b[0], reg_b[1]
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

