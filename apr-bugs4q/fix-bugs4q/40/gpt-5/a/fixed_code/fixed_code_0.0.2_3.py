from qiskit import Aer, QuantumCircuit, assemble
from qiskit.visualization import array_to_latex

# Creating a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare |0⟩ on qubit 0 and |1⟩ on qubit 1 (start in |00⟩, flip qubit 1)
qc.x(1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

# Applying CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Applying Hadamard to both qubits
qc.h(0)
qc.h(1)

usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

