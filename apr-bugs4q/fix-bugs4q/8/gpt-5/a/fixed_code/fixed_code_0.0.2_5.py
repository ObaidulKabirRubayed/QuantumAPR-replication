from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# Build the 3-qubit unitary with qubit 0 as control and qubits 1,2 as targets.
# This ordering must match the order used when appending to the larger circuit.
circ = QuantumCircuit(3)
circ.crz(pi/2, 0, 1)
circ.crz(pi/4, 0, 2)
U = Operator(circ)

# Larger 4-qubit circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3-qubit operator onto [qae[0], reg_b[0], reg_b[1]]
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Show the resulting unitary
uni = Operator(qc)
print(np.round(uni.data, 1))

qc.draw('mpl')

