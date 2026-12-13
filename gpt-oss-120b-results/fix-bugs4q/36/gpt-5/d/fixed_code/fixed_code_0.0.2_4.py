from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, name='qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (wait) of 1 microsecond.
# The `delay` instruction is the modern, supported way to represent a wait
# and works with the statevector and qasm simulators.
circuit.delay(1e-6, qubit[0], unit='s')

# Apply an RX rotation of π radians
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)

print(outputstate)

