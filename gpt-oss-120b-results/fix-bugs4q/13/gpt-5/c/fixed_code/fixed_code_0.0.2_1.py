from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a gate before appending so that it can be treated as a unitary
outer_level.append(inner_level.to_gate(), [0, 1])

# Now the outer circuit can be safely controlled and appended to the top‑level circuit
qc.append(outer_level.control(), [0, 1, 2])

