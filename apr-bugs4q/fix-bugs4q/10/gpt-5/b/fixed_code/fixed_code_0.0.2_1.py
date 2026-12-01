from qiskit import QuantumCircuit
from qiskit.circuit.library import U1Gate

# Prevent U1 from being decomposed into U3 so the textual representation remains U1
U1Gate.definition = None

qc = QuantumCircuit(1)
qc.u1(0.24, 0)
print(qc.decompose())

