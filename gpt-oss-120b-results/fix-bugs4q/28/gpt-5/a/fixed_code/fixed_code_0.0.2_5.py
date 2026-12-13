from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
# The identity gate was renamed from `iden` to `id` in newer Qiskit versions.
circuit.id(0)

print(circuit)

