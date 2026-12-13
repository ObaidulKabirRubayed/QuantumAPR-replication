from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info.operators import Operator

# Define the 3‑qubit circuit that implements the desired controlled‑RZ gates.
# Qubit 2 is the control, qubits 0 and 1 are the targets.
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Convert the circuit to an Operator.
U = Operator(circ)

# Larger circuit with two registers: one for the control (qae) and one for the targets (reg_b).
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the operator U to the larger circuit.
# The order of qargs must follow the ordering of qubits in `circ`:
#   circ qubits [0, 1, 2]  ->  target0, target1, control
# Therefore we map: target0 → reg_b[0], target1 → reg_b[1], control → qae[0].
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# Convert the whole circuit back to an Operator for inspection.
uni = Operator(qc)

# Print the matrix rounded to one decimal place for verification.
print(np.round(uni.data, 1))

# Optional: draw the circuit (requires matplotlib).
qc.draw('mpl')

