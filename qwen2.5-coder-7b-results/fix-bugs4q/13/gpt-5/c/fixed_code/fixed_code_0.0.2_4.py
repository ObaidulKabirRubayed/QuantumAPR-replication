from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
inner_level = inner_level.decompose()  # Decompose the nested circuit

outer_level.append(inner_level, [0,1])

qc.append(outer_level.control(), [0,1,2])

