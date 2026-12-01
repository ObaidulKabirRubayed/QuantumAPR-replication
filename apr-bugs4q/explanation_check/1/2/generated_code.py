from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Use controlled X gates which support label and ctrl_state, then append to the circuit.
cx_gate = XGate().control(1, label='Label', ctrl_state=0)
qc.append(cx_gate, [0, 1])

ccx_gate = XGate().control(2, label='Label', ctrl_state=1)
qc.append(ccx_gate, [0, 1, 2])

