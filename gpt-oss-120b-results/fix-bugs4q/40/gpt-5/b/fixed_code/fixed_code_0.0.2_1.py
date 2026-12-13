from qiskit import *
from qiskit.visualization import *

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ and the state of the second qubit to |1⟩.
# The `initialize` method expects a statevector (list of amplitudes) and the qubit index.
qc.initialize([1, 0], 0)  # |0> on qubit 0
qc.initialize([0, 1], 1)  # |1> on qubit 1
# Alternative approach:
# qc.reset(0)
# qc.reset(1)
# qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the control qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Obtain the unitary matrix of the circuit using the unitary simulator
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

