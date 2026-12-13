from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# ----------------------------------------------------------------------
# 1. Build a 3‑qubit sub‑circuit that implements the desired controlled‑Rz
#    gates.  In this sub‑circuit qubit 2 is the control and qubits 0,1 are
#    the targets.
# ----------------------------------------------------------------------
sub_circ = QuantumCircuit(3)
sub_circ.crz(pi / 2, 2, 0)   # CRZ(π/2) with control = 2, target = 0
sub_circ.crz(pi / 4, 2, 1)   # CRZ(π/4) with control = 2, target = 1
U = Operator(sub_circ)       # Convert the sub‑circuit to an Operator

# ----------------------------------------------------------------------
# 2. Create the full 4‑qubit circuit (two registers of size 2).
# ----------------------------------------------------------------------
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# ----------------------------------------------------------------------
# 3. Append the operator to the full circuit.
#    The order of qubits supplied to `append` must match the ordering of
#    the original sub‑circuit (qubit 0,1,2).  We want:
#        sub_circ qubit 0 -> reg_b[0]
#        sub_circ qubit 1 -> reg_b[1]
#        sub_circ qubit 2 -> qae[0]   (the control)
#    Therefore the correct mapping list is [reg_b[0], reg_b[1], qae[0]].
# ----------------------------------------------------------------------
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# ----------------------------------------------------------------------
# 4. Verify the resulting unitary matrix (optional).
# ----------------------------------------------------------------------
uni = Operator(qc)
print(np.round(uni.data, 1))
# qc.draw('mpl')

