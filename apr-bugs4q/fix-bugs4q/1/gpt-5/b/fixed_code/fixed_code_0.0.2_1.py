from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)

# ccx() does not accept label/ctrl_state in some versions.
# Build a labeled, state-selective Toffoli via a controlled X gate and append it.
ccx_gate = XGate().control(num_ctrl_qubits=2, ctrl_state=1, label='Label')
qc.append(ccx_gate, [0, 1, 2])

