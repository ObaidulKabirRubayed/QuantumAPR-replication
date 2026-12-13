from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build the 3‑qubit unitary using CRZ gates.
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)   # control = 2, target = 0
circ.crz(pi / 4, 2, 1)   # control = 2, target = 1
U = Operator(circ)       # 3‑qubit operator

# Registers for the full 4‑qubit circuit.
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3‑qubit operator to the 4‑qubit circuit.
# Mapping: circ.qubit 0 -> reg_b[0], circ.qubit 1 -> reg_b[1], circ.qubit 2 -> qae[0]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

