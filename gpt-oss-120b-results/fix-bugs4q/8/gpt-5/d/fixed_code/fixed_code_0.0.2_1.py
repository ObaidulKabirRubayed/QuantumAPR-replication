from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from math import pi
import numpy as np

# Define a 3‑qubit circuit that implements the controlled‑Rz gates.
# Qubit 2 is the control, qubits 0 and 1 are the targets.
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)

# Convert the 3‑qubit circuit to a unitary operator.
U = Operator(circ)

# Create a 4‑qubit circuit: one control qubit (qae) and two target qubits (b).
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the unitary U to the larger circuit.
# The ordering of the qubits supplied to `append` must match the internal
# ordering of `U` (qubit 0, 1, 2 of `circ`).  In `circ` the control is the
# last qubit (index 2), so we map:
#   circ qubit 0 -> reg_b[0]
#   circ qubit 1 -> reg_b[1]
#   circ qubit 2 -> qae[0]   (the actual control qubit we want)
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# Show the resulting unitary matrix (rounded for readability).
print(np.round(qc.unitary().data, 1))

# Optional: draw the circuit.
qc.draw('mpl')

