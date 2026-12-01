from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Create a controlled-X with one control, open control (ctrl_state=0), and label
cx_open = XGate().control(num_ctrl_qubits=1, ctrl_state=0, label='Label')
qc.append(cx_open, [0, 1])

# Create a 2-controlled X (Toffoli-like) with mixed control state (ctrl_state=1 -> '01') and label
ccx_mixed = XGate().control(num_ctrl_qubits=2, ctrl_state=1, label='Label')
qc.append(ccx_mixed, [0, 1, 2])

