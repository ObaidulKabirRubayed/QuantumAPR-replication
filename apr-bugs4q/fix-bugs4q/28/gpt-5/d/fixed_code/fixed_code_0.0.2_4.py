from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # 'iden' was renamed to 'id'
print(circuit)

