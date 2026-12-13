from qiskit import QuantumCircuit

# Base circuit with 3 qubits
qc = QuantumCircuit(3)

# Define the inner circuit (to be used as a gate)
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a gate so it can be appended
inner_gate = inner_level.to_gate()

# Define the outer circuit and embed the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Make the outer circuit controllable and add it to the base circuit
qc.append(outer_level.control(), [0, 1, 2])

