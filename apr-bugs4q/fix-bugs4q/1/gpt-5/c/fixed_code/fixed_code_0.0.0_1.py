from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Use a controlled X gate to support label and ctrl_state for CX
cx_gate = XGate().control(num_ctrl_qubits=1, label='Label', ctrl_state=0)
qc.append(cx_gate, [0, 1])

# Use a 2-control X gate (Toffoli) constructed via control() to support label and ctrl_state
ccx_gate = XGate().control(num_ctrl_qubits=2, label='Label', ctrl_state=1)
qc.append(ccx_gate, [0, 1, 2])


