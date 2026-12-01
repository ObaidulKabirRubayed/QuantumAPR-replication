from qiskit import QuantumCircuit

# Top-level circuit
qc = QuantumCircuit(3)

# Create nested circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')

# Define inner operation
inner_level.x(0)

# Convert the inner QuantumCircuit to a Gate before appending
inner_gate = inner_level.to_gate(label='inner')
outer_level.append(inner_gate, [0, 1])

# Convert the outer QuantumCircuit to a Gate and then create its controlled version
controlled_outer = outer_level.to_gate(label='outer').control()

# Append the controlled outer gate to the top-level circuit
qc.append(controlled_outer, [0, 1, 2])

