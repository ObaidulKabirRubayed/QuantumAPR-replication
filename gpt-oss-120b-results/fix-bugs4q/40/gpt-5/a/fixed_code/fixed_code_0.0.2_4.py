from qiskit import *
from qiskit.visualization import *

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |0⟩ on qubit 0 and |1⟩ on qubit 1
# (initialize expects a statevector, not an integer)
qc.reset(0)
qc.reset(1)
qc.x(1)                     # flips qubit 1 to |1⟩

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control=0, target=1)
qc.cx(0, 1)

# Apply Hadamard again to both qubits
qc.h(0)
qc.h(1)

# Run the circuit on the unitary simulator and display the matrix
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

