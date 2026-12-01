from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# Build the 3-qubit unitary with control on qubit 2 and targets on 0 and 1
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# Build a 4-qubit circuit and embed the 3-qubit unitary on selected qubits
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Map circ qubits [0, 1, 2] -> [reg_b[0], reg_b[1], qae[0]]
# so that the control (circ qubit 2) becomes qae[0], and targets 0,1 become b[0], b[1]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# Show the resulting unitary
uni = Operator(qc)
print(np.round(uni.data, 1))

