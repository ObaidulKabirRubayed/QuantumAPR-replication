from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# Use the phase gate (p) instead of deprecated u1, and avoid decomposing to keep it as a phase gate
qc.p(0.24, 0)
print(qc)

