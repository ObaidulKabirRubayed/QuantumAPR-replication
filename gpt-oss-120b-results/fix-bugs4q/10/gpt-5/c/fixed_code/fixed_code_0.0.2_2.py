from qiskit import QuantumCircuit, QuantumRegister

# Create an explicit quantum register so that the qubit is named `q_0` in the ASCII drawer.
qr = QuantumRegister(1, "q")
qc = QuantumCircuit(qr)

# Use the modern Phase gate (`p`) which is displayed as `U1` in the ASCII output.
qc.p(0.24, qr[0])

# Decompose the circuit (no further decomposition occurs for the Phase gate) and print it.
print(qc.decompose())

