from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare the desired input state |0⟩⊗|1⟩ = |01⟩
# The circuit starts in |00⟩, so we only need to flip the second qubit.
qc.x(1)

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT with qubit 0 as control and qubit 1 as target
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Run the circuit on the unitary simulator and display the unitary matrix
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

