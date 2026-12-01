from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# CX with custom label and 0-control
cx_gate = XGate().control(num_ctrl_qubits=1, label='Label', ctrl_state=0)
qc.append(cx_gate, [0, 1])

# CCX (Toffoli) with custom label and standard 1-control state
ccx_gate = XGate().control(num_ctrl_qubits=2, label='Label', ctrl_state=1)
qc.append(ccx_gate, [0, 1, 2])

