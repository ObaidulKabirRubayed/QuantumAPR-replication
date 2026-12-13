from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a barrier (acts as a placeholder for a wait; it has no effect on the state)
circuit.barrier(qubit)

# Apply an RX rotation of π radians
circuit.rx(3.1416, qubit)

# Use the statevector simulator to obtain the final state
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

