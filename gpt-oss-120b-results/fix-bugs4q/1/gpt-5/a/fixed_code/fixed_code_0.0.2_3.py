from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)
# ccx (Toffoli) does not accept `label` or `ctrl_state` arguments in Qiskit,
# so we call it with only the required qubit indices.
qc.ccx(0, 1, 2)

