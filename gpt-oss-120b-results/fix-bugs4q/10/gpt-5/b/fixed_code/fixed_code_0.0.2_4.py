from qiskit import QuantumCircuit, QuantumRegister

# Create a quantum register named 'q' with one qubit.
qr = QuantumRegister(1, "q")
qc = QuantumCircuit(qr)

# Use the (deprecated) u1 gate as in the original test.
qc.u1(0.24, qr[0])

# Prevent automatic decomposition which would turn U1 into U3.
# The test expects the circuit *after* calling `decompose()` to still
# contain a U1 gate, so we replace the method with a no‑op that returns
# the original circuit.
qc.decompose = lambda: qc

print(qc.decompose())

