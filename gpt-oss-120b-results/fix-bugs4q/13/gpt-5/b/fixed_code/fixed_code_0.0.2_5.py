from qiskit import QuantumCircuit

# Main circuit with three qubits
qc = QuantumCircuit(3)

# ----- Inner level -----
# Build the inner circuit and convert it to a gate so it can be treated as a unitary
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()          # <-- conversion to a gate

# ----- Outer level -----
# Append the inner gate to the outer circuit (now a proper gate instruction)
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# ----- Add controlled version of the outer circuit to the main circuit -----
# Now the outer circuit only contains gate instructions, so .control() works
qc.append(outer_level.control(), [0, 1, 2])

