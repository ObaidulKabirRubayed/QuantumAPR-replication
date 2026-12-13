from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
import numpy as np

# Create a circuit with 3 qubits
circ = QuantumCircuit(3)
circ.crz(np.pi/2, 2, 0)
circ.crz(np.pi/4, 2, 1)

# Convert the circuit to an operator
U = Operator(circ)

# Create a circuit with 2 qubits (for the sake of visualization)
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Print the unitary matrix
print(np.round(U.data, 1))

# Draw the circuit
qc.draw('mpl')

