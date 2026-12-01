from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Create a controlled-X (CX) with an open control (ctrl_state=0) and a label.
cx_gate = XGate().control(1, label='Label', ctrl_state=0)
qc.append(cx_gate, [0, 1])

# Create a double-controlled X (CCX/Toffoli) with custom ctrl_state and label.
ccx_gate = XGate().control(2, label='Label', ctrl_state=1)
qc.append(ccx_gate, [0, 1, 2])

