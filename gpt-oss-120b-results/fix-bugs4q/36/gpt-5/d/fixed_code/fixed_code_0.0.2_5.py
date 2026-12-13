from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (wait) of 1 microsecond.
# The `delay` instruction is the modern replacement for the deprecated `wait` gate.
circuit.delay(1e-6, qubit)

# Apply an RX rotation of π radians
circuit.rx(3.1416, qubit)

# Simulate the circuit using the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

