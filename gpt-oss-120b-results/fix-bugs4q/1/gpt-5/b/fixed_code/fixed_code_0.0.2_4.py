from qiskit import QuantumCircuit
from qiskit.circuit.library import CCXGate

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)

# Use the gate class directly because QuantumCircuit.ccx does not expose
# the `label` and `ctrl_state` keyword arguments.
qc.append(CCXGate(label='Label', ctrl_state=1), [0, 1, 2])

