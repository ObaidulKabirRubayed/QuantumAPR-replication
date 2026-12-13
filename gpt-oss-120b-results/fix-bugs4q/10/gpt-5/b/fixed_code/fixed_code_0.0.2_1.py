from qiskit import QuantumCircuit, QuantumRegister

# Use a named quantum register to get the expected label "q_0"
qr = QuantumRegister(1, "q_0")
qc = QuantumCircuit(qr)

# Use the phase gate (`p`) which is the modern equivalent of `u1`.
# It retains the `U1` representation after decomposition.
qc.p(0.24, qr[0])

print(qc.decompose())

