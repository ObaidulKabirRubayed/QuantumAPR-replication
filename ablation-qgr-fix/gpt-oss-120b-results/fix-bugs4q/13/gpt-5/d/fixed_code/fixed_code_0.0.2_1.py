from qiskit import QuantumCircuit

# Create a 3-qubit circuit that will hold the controlled unitary.
qc = QuantumCircuit(3)

# Define the outer circuit (2 qubits) that will contain the inner circuit.
outer_level = QuantumCircuit(2, name='outer')

# Define the inner circuit (2 qubits) and add an X gate on qubit 0.
inner_level = QuantumCircuit(2, name='inner')
inner_level.x(0)

# Convert the inner circuit to a gate before appending it to the outer circuit.
# This ensures the instruction can be treated as a gate, which is required for
# the subsequent .control() call.
outer_level.append(inner_level.to_gate(), [0, 1])

# Create the controlled version of the outer circuit and append it to the main circuit.
qc.append(outer_level.control(), [0, 1, 2])

