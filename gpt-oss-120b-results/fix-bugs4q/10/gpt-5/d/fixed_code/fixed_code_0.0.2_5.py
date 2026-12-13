from qiskit import QuantumCircuit

# Create a 1‑qubit quantum circuit
qc = QuantumCircuit(1)

# Use the Phase gate (P) instead of the deprecated U1 gate.
# This avoids automatic decomposition into a U3 gate.
qc.p(0.24, 0)

# Print the circuit. No explicit decomposition is needed.
print(qc)

