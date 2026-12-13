from qiskit import QuantumCircuit

# Base circuit with 3 qubits (the full system)
qc = QuantumCircuit(3)

# Define the inner circuit (2 qubits) and turn it into a gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate(label='inner')   # Convert to a Gate

# Define the outer circuit (2 qubits) and append the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Convert the outer circuit to a gate (implicitly done by .control())
# and append the controlled version to the top‑level circuit
qc.append(outer_level.control(), [0, 1, 2])

