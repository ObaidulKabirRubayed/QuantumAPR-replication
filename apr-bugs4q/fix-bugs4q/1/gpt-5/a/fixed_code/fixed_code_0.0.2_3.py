from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# CX with an open control (ctrl_state=0) and a label
cx_ctrl0 = XGate().control(num_ctrl_qubits=1, label='Label', ctrl_state=0)
qc.append(cx_ctrl0, [0, 1])

# CCX (Toffoli) with ctrl_state=1 and a label
ccx_ctrl1 = XGate().control(num_ctrl_qubits=2, label='Label', ctrl_state=1)
qc.append(ccx_ctrl1, [0, 1, 2])

