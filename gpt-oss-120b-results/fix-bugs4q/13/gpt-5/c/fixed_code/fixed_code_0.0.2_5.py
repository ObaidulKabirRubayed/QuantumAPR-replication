from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a gate before appending it.
inner_gate = inner_level.to_gate()
outer_level.append(inner_gate, [0, 1])

# Now the outer circuit contains only gate instructions, so it can be controlled.
qc.append(outer_level.control(), [0, 1, 2])

