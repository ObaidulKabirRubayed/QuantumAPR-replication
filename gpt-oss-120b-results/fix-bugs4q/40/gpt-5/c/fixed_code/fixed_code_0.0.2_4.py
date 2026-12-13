from qiskit import *
from qiskit.visualization import *

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Initialize qubit 0 to |0⟩ and qubit 1 to |1⟩
# The easiest way is to reset both qubits (they start in |0⟩) and then apply X on the second qubit.
qc.reset(0)
qc.reset(1)
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control = qubit 0, target = qubit 1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Run the circuit on the unitary simulator and display the resulting unitary matrix
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc, backend=usim)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

