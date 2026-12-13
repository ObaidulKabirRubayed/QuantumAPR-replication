from qiskit import QuantumCircuit
from qiskit.circuit.library import U1Gate

qc = QuantumCircuit(1)
qc.append(U1Gate(0.24), [0])
print(qc.decompose())

