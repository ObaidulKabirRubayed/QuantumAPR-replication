from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with a single qubit and a circuit using it
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (previously called "wait") of 1 microsecond.
# The 'unit' argument specifies that the duration is given in seconds.
circuit.delay(1e-6, qubit, unit='s')

# Apply an RX rotation of π (approximately 3.1416) around the X‑axis
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()

# Retrieve and print the statevector (rounded to three decimal places for readability)
output_state = result.get_statevector(circuit, decimals=3)
print(output_state)

