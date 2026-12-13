from qiskit import QuantumCircuit

# Create a quantum circuit with three qubits
qc = QuantumCircuit(3)

# Add a CNOT (CX) gate between qubit 0 (control) and qubit 1 (target).
# The `label` and `ctrl_state` arguments are not supported by `cx`,
# so they are omitted.
qc.cx(0, 1)

# Add a Toffoli (CCX) gate with qubits 0 and 1 as controls and qubit 2 as target.
# The `label` and `ctrl_state` arguments are not supported by `ccx`,
# so they are omitted as well.
qc.ccx(0, 1, 2)

