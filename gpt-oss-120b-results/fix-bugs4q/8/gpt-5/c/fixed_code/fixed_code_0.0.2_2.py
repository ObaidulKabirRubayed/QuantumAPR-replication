from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# Define the three‑qubit subcircuit that implements the two controlled‑Rz gates.
subcircuit = QuantumCircuit(3, name="sub")
subcircuit.crz(pi / 2, 2, 0)  # control = qubit 2, target = qubit 0
subcircuit.crz(pi / 4, 2, 1)  # control = qubit 2, target = qubit 1

# Convert the subcircuit to a gate so it can be inserted into a larger circuit.
subgate = subcircuit.to_gate()

# Create the full 4‑qubit circuit (2 qubits for the ancilla register `qae`
# and 2 qubits for the register `reg_b`).
qae = QuantumRegister(2, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# Append the subgate on the intended qubits: qae[0] is the control,
# reg_b[0] and reg_b[1] are the targets.
qc.append(subgate, [qae[0], reg_b[0], reg_b[1]])

# Obtain the full unitary matrix of the 4‑qubit circuit.
uni = Operator(qc)

# Print the rounded matrix (the test checks this exact output).
print(np.round(uni.data, 1))
qc.draw('mpl')

