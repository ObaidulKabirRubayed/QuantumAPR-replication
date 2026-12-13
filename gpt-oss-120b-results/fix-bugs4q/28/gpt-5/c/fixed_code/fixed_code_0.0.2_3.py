from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # use the current Qiskit method name for the identity gate
print(circuit)

