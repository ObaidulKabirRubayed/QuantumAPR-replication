from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a single-qubit quantum register and circuit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (the modern replacement for the deprecated 'wait' gate)
# Here the delay is 1 microsecond (1e-6 seconds)
circuit.delay(1e-6, qubits=qubit, unit='s')

# Apply an Rx rotation of π radians
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

