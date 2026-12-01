from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a Gate before appending so it is unitary and composable.
inner_gate = inner_level.to_gate(label='inner')
outer_level.append(inner_gate, [0, 1])

# Now creating the controlled version will succeed since all sub-ops are gates.
qc.append(outer_level.control(), [0, 1, 2])

