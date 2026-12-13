from qiskit import QuantumCircuit, Aer, assemble
from qiskit.visualization import array_to_latex

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# -------------------------------------------------
# Prepare the desired initial state:
#   qubit‑0 → |0⟩   (already the default after reset)
#   qubit‑1 → |1⟩   (apply an X gate after reset)
# -------------------------------------------------
qc.reset(0)          # guarantees qubit‑0 is in |0⟩
qc.reset(1)          # guarantees qubit‑1 is in |0⟩
qc.x(1)              # turn qubit‑1 into |1⟩

# Apply Hadamard to both qubits
qc.h(0)
qc.h(1)

# Apply CNOT (control = qubit‑0, target = qubit‑1)
qc.cx(0, 1)

# Apply Hadamard to both qubits again
qc.h(0)
qc.h(1)

# -------------------------------------------------
# Run the circuit on the unitary simulator
# -------------------------------------------------
backend = Aer.get_backend('unitary_simulator')
qobj = assemble(qc, backend=backend)
result = backend.run(qobj).result()
unitary = result.get_unitary()

# Display the unitary matrix in LaTeX format
array_to_latex(unitary, pretext="\\text{Circuit = }\\n")

