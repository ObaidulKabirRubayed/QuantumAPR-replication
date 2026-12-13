from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info.operators import Operator

# Create a 3‑qubit circuit that implements the desired controlled‑RZ gates.
# Qubit 0 is the control (qae[0]) and qubits 1 and 2 are the targets (reg_b[0], reg_b[1]).
circ = QuantumCircuit(3)
circ.crz(pi / 2, 0, 1)  # control q0 -> target q1
circ.crz(pi / 4, 0, 2)  # control q0 -> target q2

# Turn the circuit into an Operator (unitary matrix).
U = Operator(circ)

# Build the full 4‑qubit circuit: 2 qubits for the ancilla (qae) and 2 for register b.
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3‑qubit unitary to the appropriate physical qubits.
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Get the full 4‑qubit unitary and display it rounded to 1 decimal place.
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

