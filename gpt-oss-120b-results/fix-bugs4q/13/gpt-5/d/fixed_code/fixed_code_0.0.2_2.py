from qiskit import QuantumCircuit

# create a top‑level circuit with three qubits
qc = QuantumCircuit(3)

# build the inner circuit (the unitary we want to nest)
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# convert the inner circuit to a gate so it can be treated as an instruction
inner_gate = inner_level.to_gate()

# build the outer circuit that contains the inner gate
outer_level = QuantumCircuit(2, name='outer')
outer_level.append(inner_gate, [0, 1])

# convert the outer circuit to a gate and then create its controlled version
outer_gate = outer_level.to_gate()
controlled_outer = outer_gate.control()

# finally append the controlled outer gate to the main circuit
qc.append(controlled_outer, [0, 1, 2])

