from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert nested circuits to gates before using them in other circuits or controlling
inner_gate = inner_level.to_gate(label='inner')
outer_level.append(inner_gate, [0, 1])

controlled_outer = outer_level.to_gate(label='outer').control()
qc.append(controlled_outer, [0, 1, 2])

