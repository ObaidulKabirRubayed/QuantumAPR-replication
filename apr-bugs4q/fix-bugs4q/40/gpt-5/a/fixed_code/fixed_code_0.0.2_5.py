from qiskit import *
from qiskit.visualization import *

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |01>: start in |00> by default, flip the second qubit to |1>
# (Use only unitary gates so the unitary simulator can run.)
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, control qubit 0, target qubit 1
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# display(qc.draw()) 
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

