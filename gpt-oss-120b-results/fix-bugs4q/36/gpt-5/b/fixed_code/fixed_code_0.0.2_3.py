from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Define a single‑qubit quantum register and create a circuit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (wait) of 1 µs.  The `delay` method is the proper way
# to add a wait/inactive period in recent Qiskit versions.
circuit.delay(1e-6, qubit, unit='s')

# Apply an RX rotation
circuit.rx(3.1416, qubit)

# Simulate the circuit and print the resulting statevector
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

