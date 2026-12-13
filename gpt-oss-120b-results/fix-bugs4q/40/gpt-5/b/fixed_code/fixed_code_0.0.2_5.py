from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Set the state of the first qubit to |0⟩ and the state of the second qubit to |1⟩.
# This can be done by resetting the first qubit (guarantees |0⟩) and applying an X gate to the second qubit.
qc.reset(0)   # ensures qubit 0 is in |0⟩
qc.x(1)       # flips qubit 1 from |0⟩ to |1⟩

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT operator, where the control qubit is the first qubit and the target qubit is the second qubit
qc.cx(0, 1)

# Applying Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Run the circuit on the unitary simulator
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

