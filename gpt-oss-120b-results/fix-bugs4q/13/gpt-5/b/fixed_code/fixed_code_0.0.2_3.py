from qiskit import QuantumCircuit

# Main circuit with three qubits
qc = QuantumCircuit(3)

# Define the outer circuit (2 qubits)
outer_level = QuantumCircuit(2, name='outer')

# Define the inner circuit (2 qubits) and add an X gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a gate before nesting it
inner_gate = inner_level.to_gate()
outer_level.append(inner_gate, [0, 1])

# Create a controlled version of the outer circuit and append it to the main circuit
qc.append(outer_level.control(), [0, 1, 2])

