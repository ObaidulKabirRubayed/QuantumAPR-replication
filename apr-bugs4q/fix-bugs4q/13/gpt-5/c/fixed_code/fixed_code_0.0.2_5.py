from qiskit import QuantumCircuit
qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert nested circuit into a Gate before appending
inner_gate = inner_level.to_gate()
outer_level.append(inner_gate, [0, 1])

# Convert the outer circuit to a Gate before making it controlled
outer_gate = outer_level.to_gate()
qc.append(outer_gate.control(), [0, 1, 2])

