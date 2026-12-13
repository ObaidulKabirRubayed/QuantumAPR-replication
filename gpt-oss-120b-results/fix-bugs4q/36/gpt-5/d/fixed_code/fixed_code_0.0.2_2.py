from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Define a quantum register with a single qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# The original `wait` instruction is not supported by the statevector simulator.
# It can be omitted or replaced by a barrier if a visual separation is desired.
circuit.barrier(qubit)

# Apply an RX rotation of π radians
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

