from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label')
qc.ccx(0, 1, 2, label='Label')

