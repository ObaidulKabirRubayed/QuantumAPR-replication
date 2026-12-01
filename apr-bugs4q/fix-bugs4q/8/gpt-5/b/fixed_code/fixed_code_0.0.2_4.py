from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build the 3-qubit operator with qubit indexing matching the qargs order used later:
# Operator qubit 0 -> qae[0] (control)
# Operator qubit 1 -> reg_b[0] (target)
# Operator qubit 2 -> reg_b[1] (target)
circ = QuantumCircuit(3)
circ.crz(pi/2, 0, 1)
circ.crz(pi/4, 0, 2)
U = Operator(circ)

qae = QuantumRegister(2,'qae')
reg_b = QuantumRegister(2,'b')
qc = QuantumCircuit(qae,reg_b)

# Map the operator's qubits [0,1,2] to [qae[0], reg_b[0], reg_b[1]]
qc.append(U,[qae[0],reg_b[0],reg_b[1]])

uni = Operator(qc)
print(np.round(uni.data,1))
qc.draw('mpl')

