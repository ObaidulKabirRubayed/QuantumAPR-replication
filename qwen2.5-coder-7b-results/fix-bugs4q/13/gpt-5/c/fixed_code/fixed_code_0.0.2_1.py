from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0,1])

# Decompose the inner circuit to its lowest level before appending it to the outer circuit
inner_level = inner_level.decompose()
outer_level.append(inner_level, [0,1])

qc.append(outer_level.control(), [0,1,2])

