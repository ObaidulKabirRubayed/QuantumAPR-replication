from qiskit import QuantumCircuit

# Top‑level circuit with three qubits (the extra qubit will be the control)
qc = QuantumCircuit(3)

# ----- Inner circuit -----
# This circuit will be used as a sub‑routine inside the outer circuit.
inner = QuantumCircuit(2, name="inner")
inner.x(0)                       # Simple X on the first qubit of the inner circuit

# Convert the inner circuit to a gate so that it can be treated as a unitary
# operation (instead of a raw QuantumCircuit instruction).
inner_gate = inner.to_gate()

# ----- Outer circuit -----
# The outer circuit contains the inner gate as one of its instructions.
outer = QuantumCircuit(2, name="outer")
outer.append(inner_gate, [0, 1])   # Append the inner gate to qubits 0 and 1

# ----- Controlled version -----
# Now the outer circuit can be turned into a controlled gate because it consists
# only of gate instructions (no raw QuantumCircuit objects).
controlled_outer = outer.control()

# Append the controlled outer circuit to the top‑level circuit.
qc.append(controlled_outer, [0, 1, 2])

