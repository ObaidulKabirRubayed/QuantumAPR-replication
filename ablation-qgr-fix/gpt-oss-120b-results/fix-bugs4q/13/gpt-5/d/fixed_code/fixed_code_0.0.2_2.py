from qiskit import QuantumCircuit

# Define the innermost circuit and convert it to a gate
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate()        # <-- make it a gate instruction

# Define the outer circuit and append the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])   # <-- use the gate, not the raw circuit

# Append the controlled version of the outer circuit to the top‑level circuit
qc = QuantumCircuit(3)
qc.append(outer_level.control(), [0, 1, 2])

