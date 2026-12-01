from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# Use the modern Phase gate (p) instead of deprecated u1
qc.p(0.24, 0)
print(qc.decompose())

