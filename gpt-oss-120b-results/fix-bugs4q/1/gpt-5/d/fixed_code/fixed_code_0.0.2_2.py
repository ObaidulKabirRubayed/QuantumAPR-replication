from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
# `cx` supports a `label` argument but not `ctrl_state`; remove the unsupported argument.
qc.cx(0, 1, label='Label')
# `ccx` (Toffoli) supports `label` but not `ctrl_state`; omit the unsupported argument.
qc.ccx(0, 1, 2, label='Label')

