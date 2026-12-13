from qiskit import QuantumCircuit
from qiskit.circuit.library.standard_gates import CCXGate

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)

# Use the gate class directly, which supports `label` and `ctrl_state`,
# and attach it to the circuit via `append`.
qc.append(CCXGate(label='Label', ctrl_state=1), [0, 1, 2])

