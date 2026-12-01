from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# Build inner circuit and convert it to a Gate before nesting
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate(label='inner')

# Build outer circuit using the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Convert outer circuit to a Gate, then create its controlled version
outer_gate = outer_level.to_gate(label='outer')
controlled_outer = outer_gate.control()

# Append the controlled gate to the main circuit
qc.append(controlled_outer, [0, 1, 2])

