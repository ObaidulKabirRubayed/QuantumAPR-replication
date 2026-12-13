from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
# cx supports label and ctrl_state, keep them if needed
qc.cx(0, 1, label='Label', ctrl_state=0)

# ccx (Toffoli) does NOT accept label or ctrl_state in the current Qiskit API,
# so we call it with only the required qubit indices.
qc.ccx(0, 1, 2)

