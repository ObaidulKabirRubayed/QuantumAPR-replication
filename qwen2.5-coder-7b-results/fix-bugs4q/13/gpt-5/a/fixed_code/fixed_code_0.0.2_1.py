from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

outer_level = QuantumCircuit(2, name='outer')
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)
outer_level.append(inner_level, [0,1])

# Decompose the inner circuit to its lowest level
inner_level_decomposed = QuantumCircuit.from_qasm_str(inner_level.qasm())

qc.append(outer_level.control(), [0,1,2])

