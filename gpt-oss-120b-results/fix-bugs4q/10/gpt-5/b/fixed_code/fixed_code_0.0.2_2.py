from qiskit import QuantumCircuit

# Use the Phase gate (p) which is synonymous with the deprecated U1 gate.
# It is not decomposed into a U3, so the circuit diagram matches the expected
# representation in the test suite.
qc = QuantumCircuit(1)
qc.p(0.24, 0)

print(qc.decompose())

