from qiskit import QuantumCircuit

# Main circuit with 3 qubits
qc = QuantumCircuit(3)

# Define an inner circuit (2 qubits) and turn it into a gate
inner_level = QuantumCircuit(2, name="inner")
inner_level.x(0)

# Convert the inner circuit to a gate so it can be used inside another circuit
inner_gate = inner_level.to_gate()

# Define an outer circuit (2 qubits) and append the inner gate
outer_level = QuantumCircuit(2, name="outer")
outer_level.append(inner_gate, [0, 1])

# Convert the outer circuit to a controlled gate and append it to the main circuit
qc.append(outer_level.control(), [0, 1, 2])

