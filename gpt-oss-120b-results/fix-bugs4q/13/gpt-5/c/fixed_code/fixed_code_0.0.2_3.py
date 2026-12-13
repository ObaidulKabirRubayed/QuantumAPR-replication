from qiskit import QuantumCircuit

# Main circuit with three qubits (two as target, one as control)
qc = QuantumCircuit(3)

# Build the inner circuit (the unitary we eventually want to control)
inner_level = QuantumCircuit(2, name="inner")
inner_level.x(0)                         # some operation on the inner circuit

# Convert the inner circuit to a gate (Instruction) so it can be appended
inner_gate = inner_level.to_gate()

# Build the outer circuit and append the inner gate
outer_level = QuantumCircuit(2, name="outer")
outer_level.append(inner_gate, [0, 1])

# Append the controlled version of the outer circuit to the main circuit
qc.append(outer_level.control(), [0, 1, 2])

