from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info.operators import Operator

# Build the 3‑qubit unitary that implements the two CRZ gates.
# The first qubit (index 0) is the control, the second and third are the targets.
circ = QuantumCircuit(3)
circ.crz(pi / 2, 0, 1)   # control = qubit 0, target = qubit 1
circ.crz(pi / 4, 0, 2)   # control = qubit 0, target = qubit 2
U = Operator(circ)

# Create a 4‑qubit circuit: one control qubit (qae[0]) and two target qubits (reg_b[0], reg_b[1]).
# The second qae qubit (qae[1]) remains idle and therefore acts as an identity.
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3‑qubit unitary to the appropriate qubits.
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# The overall unitary for the 4‑qubit circuit.
uni = Operator(qc)

# Display the matrix rounded to one decimal place.
print(np.round(uni.data, 1))

# Optional: visualize the circuit (requires matplotlib).
# qc.draw('mpl')

