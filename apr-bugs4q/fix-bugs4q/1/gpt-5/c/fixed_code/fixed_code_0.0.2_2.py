from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# Build a zero-controlled X (equivalent to cx with ctrl_state=0) and append it
x = XGate()
cx0 = x.control(1, ctrl_state=0)
cx0.label = 'Label'
qc.append(cx0, [0, 1])

# Build a Toffoli (ccx) with ctrl_state=1 and append it
ccx1 = x.control(2, ctrl_state=1)
ccx1.label = 'Label'
qc.append(ccx1, [0, 1, 2])

