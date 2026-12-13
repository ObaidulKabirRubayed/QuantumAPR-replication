from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply X gate
circuit.x(qubit)

# Insert a delay (the modern replacement for the removed `wait` gate)
# Here we delay for 1 microsecond (1e-6 seconds)
circuit.delay(1e-6, qubit, unit='s')

# Apply RX rotation
circuit.rx(3.1416, qubit)

# Run on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
result = execute(circuit, backend).result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

