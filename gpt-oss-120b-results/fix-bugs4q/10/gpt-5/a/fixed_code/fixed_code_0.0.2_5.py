from qiskit import QuantumCircuit

# Build a circuit with a single qubit and apply a U1 (phase) gate.
qc = QuantumCircuit(1)
qc.u1(0.24, 0)

# Printing the circuit directly shows the U1 gate without forcing a decomposition
print(qc)

