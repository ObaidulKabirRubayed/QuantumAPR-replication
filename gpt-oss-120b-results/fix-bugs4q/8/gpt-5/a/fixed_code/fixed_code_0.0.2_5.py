from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build the 3‑qubit circuit that implements the desired controlled‑Rz gates.
# In this circuit, qubit 2 is the control and qubits 0, 1 are the targets.
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)   # CRZ(π/2) with control qubit 2, target qubit 0
circ.crz(pi/4, 2, 1)   # CRZ(π/4) with control qubit 2, target qubit 1
U = Operator(circ)     # 8 × 8 unitary matrix for the 3‑qubit operation

# Create a 4‑qubit circuit: qae (2 qubits) and reg_b (2 qubits).
# We want the unitary U to act on qae[0] (as the control) and on reg_b[0], reg_b[1] (as the targets).
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# The ordering of qubits supplied to `append` must match the ordering that
# the operator `U` expects (qubit 0 → target0, qubit 1 → target1, qubit 2 → control).
# Therefore we map:
#   circ.qubit 0 → reg_b[0]
#   circ.qubit 1 → reg_b[1]
#   circ.qubit 2 → qae[0]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# Convert the full 4‑qubit circuit to an Operator and display its matrix.
uni = Operator(qc)
print(np.round(uni.data, 1))

# Optional: draw the circuit.
qc.draw('mpl')

