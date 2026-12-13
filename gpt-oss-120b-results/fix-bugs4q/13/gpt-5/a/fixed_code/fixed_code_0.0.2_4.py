from qiskit import QuantumCircuit

# Main circuit with 3 qubits (2 data + 1 control)
qc = QuantumCircuit(3)

# Define the inner circuit (the unitary we actually want to control)
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)                     # Example operation

# Convert the inner circuit to a gate so it can be treated as a single instruction
inner_gate = inner_level.to_gate()

# Define the outer circuit that contains the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Create a controlled version of the outer circuit and add it to the main circuit
qc.append(outer_level.control(), [0, 1, 2])

