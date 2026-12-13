from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# Replaced deprecated `u1` with the modern equivalent `p` (phase gate)
qc.p(0.24, 0)

print(qc.decompose())

