from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# Use a native gate equivalent to U1 that doesn't decompose into U3
qc.rz(0.24, 0)
print(qc.decompose())

