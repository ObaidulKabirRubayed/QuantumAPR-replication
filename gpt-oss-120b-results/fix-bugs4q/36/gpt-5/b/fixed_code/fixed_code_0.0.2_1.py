from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a wait (implemented as a delay in modern Qiskit)
# 1e-6 seconds on the specified qubit(s)
circuit.delay(1e-6, qubits=qubit, unit='s')

# Apply an RX rotation
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()

# Retrieve and print the statevector (rounded to 3 decimals)
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

