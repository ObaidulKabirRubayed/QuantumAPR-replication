from qiskit import QuantumCircuit

# Main circuit with three qubits; the last qubit will act as the control.
qc = QuantumCircuit(3)

# ---- Inner circuit ---------------------------------------------------------
# A simple 2‑qubit circuit that flips the first qubit.
inner = QuantumCircuit(2, name='inner')
inner.x(0)

# Convert the inner circuit to a gate first.  This makes it a valid instruction
# that can later be placed inside another circuit which we will try to control.
inner_gate = inner.to_gate()

# ---- Outer circuit ---------------------------------------------------------
# The outer circuit contains the inner gate.
outer = QuantumCircuit(2, name='outer')
outer.append(inner_gate, [0, 1])

# ---- Controlled version ----------------------------------------------------
# Now the outer circuit is composed solely of gate instructions, so it can be
# turned into a controlled operation without needing to decompose it first.
qc.append(outer.control(), [0, 1, 2])

