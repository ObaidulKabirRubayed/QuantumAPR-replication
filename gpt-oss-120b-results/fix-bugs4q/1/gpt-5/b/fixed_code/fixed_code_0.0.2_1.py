from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)          # cx supports both label and ctrl_state
qc.ccx(0, 1, 2)                                   # ccx does not accept label or ctrl_state

