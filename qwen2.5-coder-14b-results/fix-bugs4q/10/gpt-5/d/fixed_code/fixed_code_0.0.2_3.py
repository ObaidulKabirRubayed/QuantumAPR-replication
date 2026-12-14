from qiskit import *
qc = QuantumCircuit(1)
qc.u3(0.24, 0, 0, 0)
print(qc.decompose())

