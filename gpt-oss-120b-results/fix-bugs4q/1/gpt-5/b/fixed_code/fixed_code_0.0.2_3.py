from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
# cx supports the optional `label` and `ctrl_state` arguments
qc.cx(0, 1, label='Label', ctrl_state=0)

# ccx (Toffoli) does not accept `label` or `ctrl_state` as keyword arguments.
# These arguments are therefore omitted to avoid a TypeError.
qc.ccx(0, 1, 2)

