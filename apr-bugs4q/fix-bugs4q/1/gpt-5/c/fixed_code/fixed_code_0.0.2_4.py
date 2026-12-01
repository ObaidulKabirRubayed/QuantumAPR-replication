from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)

# CX with control state |0> and label
cnot_label0 = XGate().control(1, label='Label', ctrl_state=0)
qc.append(cnot_label0, [0, 1])

# CCX (Toffoli) with control state |11> and label
toffoli_label1 = XGate().control(2, label='Label', ctrl_state=1)
qc.append(toffoli_label1, [0, 1, 2])

