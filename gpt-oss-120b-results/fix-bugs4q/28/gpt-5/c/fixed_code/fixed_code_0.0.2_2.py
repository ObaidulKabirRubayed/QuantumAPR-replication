from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # use the renamed identity gate method
print(circuit)

