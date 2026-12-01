from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)
# cx already supports label and ctrl_state
qc.cx(0, 1, label='Label', ctrl_state=0)

# ccx does not accept label/ctrl_state as kwargs in some versions.
# Build a controlled-X with 2 controls instead, and set label/ctrl_state.
ccx_gate = XGate().control(2, ctrl_state=1)
ccx_gate.label = 'Label'
qc.append(ccx_gate, [0, 1, 2])

