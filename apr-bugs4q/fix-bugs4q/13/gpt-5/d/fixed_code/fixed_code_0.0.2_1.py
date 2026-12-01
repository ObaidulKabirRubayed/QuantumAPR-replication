from qiskit import QuantumCircuit

# Top-level circuit with 3 qubits (1 control + 2 targets)
qc = QuantumCircuit(3)

# Define the inner circuit and convert it to a Gate before nesting
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_gate = inner_level.to_gate(label='inner')

# Define the outer circuit and append the inner gate to it
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# Convert the outer circuit to a Gate, then create its controlled version
outer_gate = outer_level.to_gate(label='outer')
controlled_outer = outer_gate.control()

# Append the controlled outer gate to the top-level circuit
# Mapping: [control, target0, target1] -> qubits [0, 1, 2]
qc.append(controlled_outer, [0, 1, 2])

