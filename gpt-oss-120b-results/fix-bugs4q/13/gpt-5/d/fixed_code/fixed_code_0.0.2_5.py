from qiskit import QuantumCircuit

# Base circuit
qc = QuantumCircuit(3)

# Inner circuit (will be turned into a gate)
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Outer circuit (will also be turned into a gate)
outer_level = QuantumCircuit(2, name='outer')
# Append the inner circuit as a gate, not as a raw circuit instruction
outer_level.append(inner_level.to_gate(), [0, 1])

# Convert the outer circuit to a gate, then take its controlled version
controlled_outer = outer_level.to_gate().control()

# Append the controlled outer gate to the top‑level circuit
qc.append(controlled_outer, [0, 1, 2])

