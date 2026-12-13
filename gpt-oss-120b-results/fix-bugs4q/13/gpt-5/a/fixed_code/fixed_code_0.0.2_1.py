from qiskit import QuantumCircuit

# Create the base circuit that will be nested
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Create the outer circuit and append the inner circuit as a gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_level.to_gate(), [0, 1])

# Convert the outer circuit to a gate, make its controlled version,
# and append it to the top‑level circuit
qc = QuantumCircuit(3)
qc.append(outer_level.to_gate().control(), [0, 1, 2])

