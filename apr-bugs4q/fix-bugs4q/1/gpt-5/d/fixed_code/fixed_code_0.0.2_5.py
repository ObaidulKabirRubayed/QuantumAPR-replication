from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

qc = QuantumCircuit(3)
qc.append(XGate(label='Label').control(1, ctrl_state=0), [0, 1])
qc.append(XGate(label='Label').control(2, ctrl_state=1), [0, 1, 2])

