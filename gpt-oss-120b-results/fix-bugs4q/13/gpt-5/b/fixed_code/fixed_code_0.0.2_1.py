from qiskit import QuantumCircuit

# Main circuit with three qubits
qc = QuantumCircuit(3)

# Define the inner circuit and convert it to a Gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()          # <-- convert to a gate

# Define the outer circuit and embed the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])      # <-- use the gate, not the raw circuit

# Create a controlled version of the outer circuit and append it to the main circuit
qc.append(outer_level.control(), [0, 1, 2])

