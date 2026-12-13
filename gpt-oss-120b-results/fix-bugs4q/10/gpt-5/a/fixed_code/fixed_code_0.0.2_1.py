from qiskit import QuantumCircuit

# Use the Phase gate (`p`) instead of the deprecated `u1` gate.
# The Phase gate is a native gate in modern Qiskit and will not be
# automatically decomposed into a U3 gate when the circuit is printed.
qc = QuantumCircuit(1)
qc.p(0.24, 0)

# Directly print the circuit; no explicit decomposition is required.
print(qc)

