from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a gate before appending it.
# This ensures that all instructions in `outer_level` are unitary gates,
# allowing the outer circuit to be turned into a controlled unitary.
outer_level.append(inner_level.to_gate(), [0, 1])

qc.append(outer_level.control(), [0, 1, 2])

