from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build the subcircuit that will act on three qubits:
#   - qubit 0  : control (the qae qubit)
#   - qubit 1  : first target  (reg_b[0])
#   - qubit 2  : second target (reg_b[1])
# The original code used the control on the third qubit, which caused a
# mismatch when the operator was appended to a larger circuit.
circ = QuantumCircuit(3)
circ.crz(pi / 2, 0, 1)   # control = 0, target = 1
circ.crz(pi / 4, 0, 2)   # control = 0, target = 2
U = Operator(circ)

# Registers for the full 4‑qubit circuit (2 qubits for the ancilla/AE and
# 2 qubits for the 'b' register).  We only use three of them for the
# operator 'U', mapping its qubits to the intended physical qubits.
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the operator, matching the ordering defined in 'circ'.
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

