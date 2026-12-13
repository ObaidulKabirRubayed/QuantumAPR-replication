from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# ----------------------------------------------------------------------
# 1. Build the 3‑qubit unitary that contains the two CRZ gates.
#    In this circuit qubit 2 is the control, qubits 0 and 1 are the targets.
# ----------------------------------------------------------------------
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)

# Convert the circuit to a gate (instruction) that can be appended later.
# Using .to_gate() (or .to_instruction()) is required because Operator
# itself is not a Qiskit Instruction.
U_gate = Operator(circ).to_gate()

# ----------------------------------------------------------------------
# 2. Create a larger circuit (4 qubits) where we want the control to be
#    the first qubit of the 'qae' register and the targets to be the
#    two qubits of the 'b' register.
# ----------------------------------------------------------------------
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the previously built unitary.
# The order of the qubits supplied must match the ordering used when the
# unitary was created: [target0, target1, control].
# Therefore we map: target0 -> reg_b[0], target1 -> reg_b[1], control -> qae[0].
qc.append(U_gate, [reg_b[0], reg_b[1], qae[0]])

# ----------------------------------------------------------------------
# 3. Show the resulting 4‑qubit unitary matrix.
# ----------------------------------------------------------------------
uni = Operator(qc)
print(np.round(uni.data, 1))

# Optional: draw the circuit (requires matplotlib)
qc.draw('mpl')

