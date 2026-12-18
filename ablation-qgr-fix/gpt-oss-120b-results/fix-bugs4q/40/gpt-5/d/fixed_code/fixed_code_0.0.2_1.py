from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Prepare the desired initial state:
#   qubit 0 -> |0⟩  (already the default state)
#   qubit 1 -> |1⟩  (apply an X gate to flip it)
qc.reset(0)      # ensure qubit 0 is |0⟩
qc.reset(1)      # ensure qubit 1 is |0⟩
qc.x(1)          # map qubit 1 to |1⟩

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control = qubit 0, target = qubit 1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# Simulate the unitary of the circuit
usim = Aer.get_backend('unitary_simulator')
qobj = assemble(qc, backend=usim)
unitary = usim.run(qobj).result().get_unitary()
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

