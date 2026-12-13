from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Build a 3‑qubit circuit that implements the two controlled‑RZ gates.
# The control qubit is the third qubit (index 2) and the targets are the first
# and second qubits (indices 0 and 1).
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Convert the 3‑qubit circuit to an Operator.
U = Operator(circ)

# Register layout for the 4‑qubit circuit: one ancilla/control qubit (qae)
# and a two‑qubit register (reg_b) that will receive the controlled rotations.
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3‑qubit operator to the 4‑qubit circuit.
# The operator expects qubits in the order (target0, target1, control).
# Therefore we map the operator's qubits to [reg_b[0], reg_b[1], qae[0]].
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# The resulting unitary for the full 4‑qubit system.
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

