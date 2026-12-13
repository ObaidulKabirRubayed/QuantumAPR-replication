from qiskit import QuantumCircuit, QuantumRegister

# Create a quantum register named 'q' with a single qubit
qreg = QuantumRegister(1, "q")

# Build the circuit using the phase (P) gate, which is the modern
# replacement for the deprecated U1 gate.
qc = QuantumCircuit(qreg)
qc.p(0.24, qreg[0])

# Decompose the circuit (the P gate remains a U1 in the textual
# representation, matching the expected test output).
print(qc.decompose())

