from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
# cx and ccx do not accept `ctrl_state` (and older versions may not accept `label`).
# Use the default signatures without these unsupported parameters.
qc.cx(0, 1)
qc.ccx(0, 1, 2)

