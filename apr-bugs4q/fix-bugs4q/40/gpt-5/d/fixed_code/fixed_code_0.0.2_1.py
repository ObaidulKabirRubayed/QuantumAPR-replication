from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Put |0> on qubit 0 (default) and |1> on qubit 1 by applying X to qubit 1
qc.x(1)

# display(qc.draw())

# Use the unitary simulator (only unitary operations are present)
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

