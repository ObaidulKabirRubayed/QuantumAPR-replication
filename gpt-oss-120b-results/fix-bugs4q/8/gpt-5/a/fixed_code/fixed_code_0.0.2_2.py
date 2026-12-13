from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
import numpy as np
from math import pi

# ----------------------------------------------------------------------
# Build the 3‑qubit unitary that we want to reuse.
# The first qubit (index 0) will act as the control (qae),
# the second and third qubits (indices 1 and 2) are the targets (b).
# ----------------------------------------------------------------------
circ = QuantumCircuit(3)
circ.crz(pi / 2, 0, 1)   # CRZ with control=0, target=1
circ.crz(pi / 4, 0, 2)   # CRZ with control=0, target=2

# Convert the circuit to a unitary operator.
U = Operator(circ)

# ----------------------------------------------------------------------
# Create the full 4‑qubit circuit: two qubits for qae and two for b.
# ----------------------------------------------------------------------
qae = QuantumRegister(2, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# Append the 3‑qubit operator on the appropriate wires:
#   qae[0]  → control,
#   reg_b[0] → first target,
#   reg_b[1] → second target.
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Obtain the total unitary of the 4‑qubit circuit.
uni = Operator(qc)

# Show the matrix (rounded for readability) and the circuit diagram.
print(np.round(uni.data, 3))
qc.draw("mpl")

