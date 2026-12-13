from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# Define the inner circuit and convert it to a gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()  # Convert to a gate so it can be embedded

# Define the outer circuit and embed the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Append the controlled version of the outer circuit to the top‑level circuit
qc.append(outer_level.control(), [0, 1, 2])

