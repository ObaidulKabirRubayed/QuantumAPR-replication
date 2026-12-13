from qiskit import *
qc = QuantumCircuit(1)
qc.u3(0, 0, 0.24)
print(qc.decompose())

