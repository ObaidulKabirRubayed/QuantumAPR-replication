from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0, 1])

# Convert the outer circuit (which contains the inner circuit) to a gate
# before applying the control operation. This avoids the error that arises
# when trying to control a circuit that still contains sub‑circuits.
outer_gate = outer_level.to_gate()
qc.append(outer_gate.control(), [0, 1, 2])

