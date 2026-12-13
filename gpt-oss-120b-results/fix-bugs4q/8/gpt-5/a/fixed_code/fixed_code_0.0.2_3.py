from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from math import pi
import numpy as np

# ------------------------------------------------------------
# 1. Build the 3‑qubit unitary using the desired CRZ gates.
#    In this circuit the qubit ordering is:
#    [target0 (q0), target1 (q1), control (q2)].
# ------------------------------------------------------------
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)   # control = qubit 2, target = qubit 0
circ.crz(pi / 4, 2, 1)   # control = qubit 2, target = qubit 1
U = Operator(circ)

# ------------------------------------------------------------
# 2. Create a larger 4‑qubit circuit (2 qubits for qae and 2 for b).
# ------------------------------------------------------------
qae = QuantumRegister(2, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# ------------------------------------------------------------
# 3. Append the 3‑qubit unitary to the appropriate qubits.
#    The order of qubits supplied to ``append`` must match the
#    order used when the Operator was created.
#    Original order: [target0, target1, control]
#    Desired mapping: target0 → reg_b[0],
#                     target1 → reg_b[1],
#                     control → qae[0]
# ------------------------------------------------------------
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# ------------------------------------------------------------
# 4. Get the full 4‑qubit unitary and print it.
# ------------------------------------------------------------
full_U = Operator(qc)
print(np.round(full_U.data, 1))

# Optional: visualise the circuit
qc.draw("mpl")

