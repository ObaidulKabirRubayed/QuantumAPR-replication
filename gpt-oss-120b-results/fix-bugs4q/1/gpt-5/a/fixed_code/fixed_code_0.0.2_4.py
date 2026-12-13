from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)
# The `ccx` (Toffoli) gate does not accept `label` or `ctrl_state` arguments,
# so they are omitted to avoid a TypeError.
qc.ccx(0, 1, 2)

