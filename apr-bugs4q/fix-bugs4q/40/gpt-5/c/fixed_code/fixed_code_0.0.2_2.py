from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# All qubits start in |0>. Set the second qubit to |1> using an X gate.
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Get the unitary of the circuit using the unitary simulator
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
result = usim.run(qobj).result()
unitary = result.get_unitary(0)
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

