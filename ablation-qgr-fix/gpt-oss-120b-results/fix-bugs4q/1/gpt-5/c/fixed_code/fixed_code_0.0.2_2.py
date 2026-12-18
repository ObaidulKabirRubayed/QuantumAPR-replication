from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label')          # removed unsupported ctrl_state argument
qc.ccx(0, 1, 2)                     # removed unsupported label and ctrl_state arguments

