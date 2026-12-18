from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a single‑qubit quantum register and a circuit using it
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (the modern replacement for the deprecated ``wait`` gate)
# 1 µs expressed in seconds; ``unit='s'`` tells Qiskit the delay is in seconds.
circuit.delay(1e-6, qubit, unit='s')

# Apply an RX rotation
circuit.rx(3.1416, qubit)

# Run the circuit on the state‑vector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)

print(outputstate)

