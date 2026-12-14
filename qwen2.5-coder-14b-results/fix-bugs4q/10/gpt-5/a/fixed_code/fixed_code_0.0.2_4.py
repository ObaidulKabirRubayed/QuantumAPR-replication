from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u1(0.24, 0)
decomposed_qc = qc.decompose()
print(decomposed_qc)

