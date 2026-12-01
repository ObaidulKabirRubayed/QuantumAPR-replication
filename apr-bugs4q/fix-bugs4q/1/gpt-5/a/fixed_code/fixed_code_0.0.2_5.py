from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Use a controlled-X gate with a 0-control (inverted control) and a label
cx_gate = XGate().control(num_ctrl_qubits=1, label='Label', ctrl_state=0)
qc.append(cx_gate, [0, 1])

# Use a 2-controlled-X (Toffoli-like) gate with a custom control state and a label
ccx_gate = XGate().control(num_ctrl_qubits=2, label='Label', ctrl_state=1)
qc.append(ccx_gate, [0, 1, 2])

