from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

# Build nested circuits
outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert nested QuantumCircuits to Gates before composing/controlling
inner_gate = inner_level.to_gate(label='inner')
outer_level.append(inner_gate, [0, 1])

outer_gate = outer_level.to_gate(label='outer')
controlled_outer = outer_gate.control()

# Append controlled gate: [control] + [targets]
qc.append(controlled_outer, [0, 1, 2])

