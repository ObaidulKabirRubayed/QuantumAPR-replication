from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# ----------------------------------------------------------------------
# Build a 3‑qubit sub‑circuit that implements the two controlled‑RZ gates.
# The first qubit in this sub‑circuit will be used as the control (the
# qae[0] register later), and the second and third qubits will be the
# targets (reg_b[0] and reg_b[1]).
# ----------------------------------------------------------------------
sub_circ = QuantumCircuit(3)
sub_circ.crz(pi / 2, 0, 1)   # CRZ(π/2) with control 0 → target 1
sub_circ.crz(pi / 4, 0, 2)   # CRZ(π/4) with control 0 → target 2

# Convert the sub‑circuit to an Operator.
U = Operator(sub_circ)

# ----------------------------------------------------------------------
# Main circuit: two registers (qae and b) each of size 2.
# ----------------------------------------------------------------------
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the previously built operator, mapping its qubits to the
# appropriate physical qubits in the main circuit.
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Obtain the full unitary of the composed circuit and display it.
uni = Operator(qc)
print(np.round(uni.data, 1))

# Visualise the circuit (optional).
qc.draw('mpl')

