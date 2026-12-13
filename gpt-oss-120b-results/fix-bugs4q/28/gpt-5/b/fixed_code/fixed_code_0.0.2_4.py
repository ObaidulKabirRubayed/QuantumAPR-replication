from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # use the correct identity gate method name
print(circuit)

