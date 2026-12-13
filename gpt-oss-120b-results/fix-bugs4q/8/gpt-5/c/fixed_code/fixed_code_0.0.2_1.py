from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info.operators import Operator
from math import pi
import numpy as np

# Subcircuit defining the unitary on three qubits:
# qubit indices: 0 = target1, 1 = target2, 2 = control
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)  # control=2, target=0
circ.crz(pi / 4, 2, 1)  # control=2, target=1
U = Operator(circ)      # 8x8 unitary acting on the three qubits above

# Main circuit: first register (qae) holds the control qubit,
# second register (reg_b) holds the two target qubits.
qae = QuantumRegister(2, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# Append the unitary U.  The order of qubits supplied must match the order
# used when building `circ`: [target1, target2, control].
# Here target1 -> reg_b[0], target2 -> reg_b[1], control -> qae[0].
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# For verification (optional):
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')

