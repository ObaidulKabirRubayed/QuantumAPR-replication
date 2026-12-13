from qiskit import QuantumCircuit

# Top‑level circuit with three qubits
qc = QuantumCircuit(3)

# ----- Build the inner circuit -----
inner = QuantumCircuit(2, name='inner')
inner.x(0)

# Convert the inner circuit to a gate so it can be used as an instruction
inner_gate = inner.to_gate()

# ----- Build the outer circuit that contains the inner gate -----
outer = QuantumCircuit(2, name='outer')
outer.append(inner_gate, [0, 1])

# Create a controlled version of the outer circuit (now possible because it only contains gate instructions)
outer_ctrl = outer.control()

# Append the controlled outer circuit to the top‑level circuit
qc.append(outer_ctrl, [0, 1, 2])

