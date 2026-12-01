from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # Identity gate (renamed from 'iden')
print(circuit)

