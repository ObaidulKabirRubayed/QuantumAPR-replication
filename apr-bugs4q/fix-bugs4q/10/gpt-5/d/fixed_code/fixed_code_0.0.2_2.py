from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# Use the Phase gate (p), the canonical replacement for the deprecated u1 gate.
# This avoids decomposition into U3 and preserves the intended phase operation.
qc.p(0.24, 0)

print(qc.decompose())

