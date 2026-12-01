from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Use controlled XGate constructions that accept label and ctrl_state across versions.
# 1-controlled X (CX) with control state 0
cx_gate = XGate().control(1, ctrl_state=0, label='Label')
qc.append(cx_gate, [0, 1])

# 2-controlled X (CCX/Toffoli) with specified control state
ccx_gate = XGate().control(2, ctrl_state=1, label='Label')
qc.append(ccx_gate, [0, 1, 2])

