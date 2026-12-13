from qiskit import QuantumCircuit, I

circuit = QuantumCircuit(1)
circuit.append(I, [0])
print(circuit)

