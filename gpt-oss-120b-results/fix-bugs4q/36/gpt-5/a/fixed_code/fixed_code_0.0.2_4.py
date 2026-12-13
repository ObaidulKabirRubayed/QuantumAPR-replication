from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with a single qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Replace the deprecated `wait` gate with the supported `delay` instruction.
# The delay is specified in seconds (unit='s') here.
circuit.delay(1e-6, qubit, unit='s')

# Apply an RX rotation
circuit.rx(3.1416, qubit)

# Execute the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()

# Retrieve and print the statevector
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

