from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# ----------------------------------------------------------------------
# Build the 3‑qubit unitary that performs the two controlled‑Rz gates.
# The control is qubit 2, the targets are qubits 0 and 1.
# ----------------------------------------------------------------------
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)

# Convert the circuit to an Operator (unitary matrix)
U = Operator(circ)

# ----------------------------------------------------------------------
# Create a 4‑qubit circuit consisting of a 2‑qubit register `qae`
# (only qae[0] will be used as the control) and a 2‑qubit register `reg_b`
# (the two target qubits).
# ----------------------------------------------------------------------
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3‑qubit unitary. The order of the arguments must match the
# ordering of the qubits inside `circ`:
#   circ.qubit 0 -> reg_b[0] (first target)
#   circ.qubit 1 -> reg_b[1] (second target)
#   circ.qubit 2 -> qae[0]   (control)
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# Convert the full 4‑qubit circuit into an Operator for comparison
uni = Operator(qc)

# Display the rounded unitary matrix (optional)
print(np.round(uni.data, 1))

# Draw the circuit (optional)
qc.draw('mpl')

