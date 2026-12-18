from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# The `cx` gate supports the `label` and `ctrl_state` arguments.
qc.cx(0, 1, label='Label', ctrl_state=0)

# The `ccx` (Toffoli) gate does **not** accept `label` or `ctrl_state` as arguments.
# These unsupported keyword arguments have been removed to prevent a TypeError.
qc.ccx(0, 1, 2)

