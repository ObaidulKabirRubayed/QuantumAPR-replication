from qiskit import QuantumCircuit

# Use Phase (p) gate instead of deprecated u1 to avoid decomposition into U3
qc = QuantumCircuit(1)
qc.p(0.24, 0)

# Decomposition now maps PhaseGate to RZ (not U3)
print(qc.decompose())

