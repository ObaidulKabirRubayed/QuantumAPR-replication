from qiskit import QuantumCircuit

# Use PhaseGate (p) instead of deprecated u1 to avoid decomposition into U3
qc = QuantumCircuit(1)
qc.p(0.24, 0)
print(qc.decompose())

