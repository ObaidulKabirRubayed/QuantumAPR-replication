from qiskit import QuantumCircuit

# Create a quantum circuit with one qubit
qc = QuantumCircuit(1)

# Use the Phase (P) gate, which is the modern replacement for the deprecated U1 gate
qc.p(0.24, 0)

# Print the circuit; no explicit decomposition is needed because the Phase gate is a native gate
print(qc)

