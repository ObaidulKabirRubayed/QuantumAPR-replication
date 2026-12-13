from qiskit import QuantumCircuit, QuantumRegister, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (wait) of 1 microsecond.  The Delay gate replaces the deprecated `wait` gate.
circuit.delay(1e-6, qubit, unit='s')

# Apply an RX rotation
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
result = execute(circuit, backend).result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

