from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)

# Create a 2-controlled X (Toffoli) gate that supports label and ctrl_state
ccx_gate = XGate().control(num_ctrl_qubits=2, label='Label', ctrl_state=1)
qc.append(ccx_gate, [0, 1, 2])

