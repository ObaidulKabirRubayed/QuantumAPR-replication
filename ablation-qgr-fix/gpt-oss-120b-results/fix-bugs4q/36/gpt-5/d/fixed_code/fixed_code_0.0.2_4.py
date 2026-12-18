from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (the modern equivalent of the deprecated wait gate)
# Here we delay for 1 microsecond (1e-6 seconds)
circuit.delay(1e-6, qubit, unit='s')

# Apply an RX rotation of π radians
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)

print(outputstate)

