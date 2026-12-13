from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare the desired input state |0⟩⊗|1⟩
# Reset both qubits to |0⟩ and then apply an X gate to the second qubit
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

# Simulate the circuit using the unitary simulator and display the matrix
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc, backend=usim)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\n")

