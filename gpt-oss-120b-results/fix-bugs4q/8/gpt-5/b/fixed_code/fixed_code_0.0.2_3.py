from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from math import pi
import numpy as np

# ----------------------------------------------------------------------
# Sub‑circuit that implements the two controlled‑RZ gates.
# Qubit 0 will be the control (the first qubit of the larger circuit),
# qubits 1 and 2 are the targets (the two qubits of the second register).
# ----------------------------------------------------------------------
sub_circ = QuantumCircuit(3)
sub_circ.crz(pi / 2, 0, 1)  # CRZ with control = 0, target = 1
sub_circ.crz(pi / 4, 0, 2)  # CRZ with control = 0, target = 2

# Convert the sub‑circuit to an Operator (3‑qubit unitary)
U = Operator(sub_circ)

# ----------------------------------------------------------------------
# Main registers: 2 qubits for the control register (qae) and
# 2 qubits for the target register (b). Only the first qubit of qae
# participates in the sub‑circuit.
# ----------------------------------------------------------------------
qae = QuantumRegister(2, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# Append the 3‑qubit operator, mapping its qubits to the desired registers.
# The order [qae[0], reg_b[0], reg_b[1]] matches the ordering used when
# building `sub_circ` (control, target‑1, target‑2).
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Convert the full 4‑qubit circuit to an Operator and display its matrix.
uni = Operator(qc)
print(np.round(uni.data, 1))

