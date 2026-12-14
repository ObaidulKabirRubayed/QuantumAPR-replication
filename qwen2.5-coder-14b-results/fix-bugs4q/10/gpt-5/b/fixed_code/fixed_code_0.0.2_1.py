from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)  # Use the p method instead of u1
print(qc.decompose())

