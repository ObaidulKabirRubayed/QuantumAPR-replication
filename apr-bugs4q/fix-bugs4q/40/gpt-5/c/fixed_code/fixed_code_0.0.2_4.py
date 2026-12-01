from qiskit import *
from qiskit.visualization import *

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01>: leave qubit 0 as |0>, flip qubit 1 to |1> using a unitary gate
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT with control qubit 0 and target qubit 1
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Simulate the circuit unitary
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

