from qiskit import QuantumCircuit

# Create the inner circuit and convert it to a gate.
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()

# Create the outer circuit and append the inner gate (not the raw circuit).
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Convert the outer circuit to a gate so that it can be controlled.
outer_gate = outer_level.to_gate()

# Build the top‑level circuit and append the controlled version of the outer gate.
qc = QuantumCircuit(3)
qc.append(outer_gate.control(), [0, 1, 2])

