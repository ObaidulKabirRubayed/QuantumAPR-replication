from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # replaced deprecated `iden` with the current `id` gate
print(circuit)

