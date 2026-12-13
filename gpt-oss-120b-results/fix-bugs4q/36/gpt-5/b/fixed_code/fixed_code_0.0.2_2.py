from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Define a single-qubit quantum register and circuit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate, a short delay, and an RX rotation
circuit.x(qubit)
# Use the modern `delay` instruction instead of the removed `wait` method
circuit.delay(1e-6, qubit, unit='s')
circuit.rx(3.1416, qubit)

# Execute the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

