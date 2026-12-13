from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the nested circuit to a Gate before appending to ensure unitary operations
inner_gate = inner_level.to_gate(label='inner')
outer_level.append(inner_gate, [0, 1])

# Create a controlled version of the outer circuit and append it to qc
outer_gate = outer_level.to_gate(label='outer')
qc.append(outer_gate.control(), [0, 1, 2])


