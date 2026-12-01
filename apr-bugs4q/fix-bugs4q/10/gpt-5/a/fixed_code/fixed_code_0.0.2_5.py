from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# U1(λ) is equivalent to a phase rotation; use the modern PhaseGate (p) API
qc.p(0.24, 0)
print(qc.decompose())

