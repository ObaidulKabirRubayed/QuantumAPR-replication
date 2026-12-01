from qiskit import *
from qiskit.visualization import *

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state to |0⟩ on qubit 0 (default) and |1⟩ on qubit 1 using a unitary gate
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# display(qc.draw())
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
result = usim.run(qobj).result()
unitary = result.get_unitary(qc)
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

