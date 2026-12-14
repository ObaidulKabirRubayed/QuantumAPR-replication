from qiskit import QuantumCircuit
qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_level = inner_level.to_gate()  # Convert the inner_level to a gate
outer_level.append(inner_level, [0,1])

qc.append(outer_level.control(), [0,1,2])

