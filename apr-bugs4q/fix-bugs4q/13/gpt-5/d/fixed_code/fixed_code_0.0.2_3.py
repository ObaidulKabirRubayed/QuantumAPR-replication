from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the nested circuit to a Gate before appending so it becomes a gate instruction
inner_gate = inner_level.to_gate()
outer_level.append(inner_gate, [0, 1])

# Convert the outer circuit to a Gate and then create its controlled version
controlled_outer = outer_level.to_gate().control()
qc.append(controlled_outer, [0, 1, 2])

