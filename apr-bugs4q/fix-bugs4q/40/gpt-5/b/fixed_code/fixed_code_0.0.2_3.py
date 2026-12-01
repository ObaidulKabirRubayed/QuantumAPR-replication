from qiskit import *
from qiskit.visualization import *
#Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |0⟩ on qubit 0 and |1⟩ on qubit 1 using only unitary gates (required by unitary_simulator)
qc.x(1)

#Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

#Applying CNOT operator, where the controller qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

#Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

#display(qc.draw()) 
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

