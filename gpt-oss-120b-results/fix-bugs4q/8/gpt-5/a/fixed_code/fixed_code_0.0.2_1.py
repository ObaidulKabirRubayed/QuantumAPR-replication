from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
import numpy as np
from math import pi

# ----------------------------------------------------------------------
# 1. Create the 3‑qubit subcircuit that contains the two controlled‑Rz gates.
#    In this subcircuit qubit 2 is the control and qubits 0 and 1 are
#    the targets.
# ----------------------------------------------------------------------
sub_circ = QuantumCircuit(3)
sub_circ.crz(pi / 2, 2, 0)   # CRZ with control = 2, target = 0
sub_circ.crz(pi / 4, 2, 1)   # CRZ with control = 2, target = 1

# Turn the subcircuit into an Operator (8 × 8 matrix).
U = Operator(sub_circ)

# ----------------------------------------------------------------------
# 2. Build the full 4‑qubit circuit.  It contains two ancilla qubits
#    (qae) and two data qubits (b).  Only qae[0] participates as the
#    control for the two CRZ gates; qae[1] is unused.
# ----------------------------------------------------------------------
qae = QuantumRegister(2, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# IMPORTANT: the order of the qubits supplied to `append` must match the
# ordering used when the Operator `U` was created.  In `sub_circ` the order
# is [target0, target1, control]; therefore we map them accordingly.
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# Obtain the full 4‑qubit unitary and display it (rounded for readability).
full_U = Operator(qc)
print(np.round(full_U.data, 3))

# Optional visualisation
qc.draw('mpl')

