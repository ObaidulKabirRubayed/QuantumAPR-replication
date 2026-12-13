from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)  # Phase gate equivalent to the former U1 gate
print(qc.decompose())

