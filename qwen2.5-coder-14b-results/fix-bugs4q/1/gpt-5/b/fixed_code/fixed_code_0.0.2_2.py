from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)
# qc.ccx(0, 1, 2, label='Label', ctrl_state=1)  # This line is commented out because ccx does not accept label or ctrl_state

