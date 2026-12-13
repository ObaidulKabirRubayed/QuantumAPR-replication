from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply X gate
circuit.x(qubit)

# Insert a short idle period.
# The old `wait` gate has been deprecated; use `delay` instead.
# Here we delay for 1 microsecond (1e-6 s). The statevector simulator
# treats a delay as an identity operation, so the result is unchanged.
circuit.delay(1e-6, qubit, unit='s')

# Apply Rx rotation of π radians
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

