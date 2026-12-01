from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# Use the Phase gate (p), which is the modern equivalent of U1(λ)
qc.p(0.24, 0)
print(qc.decompose())

