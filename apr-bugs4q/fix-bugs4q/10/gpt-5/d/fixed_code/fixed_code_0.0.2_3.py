from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)  # Use phase (P) gate instead of deprecated U1
print(qc.decompose())

