from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a single‑qubit quantum register
qr = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qr)

# Apply an X gate
circuit.x(qr)

# Insert a delay (wait) of 1 µs.  In modern Qiskit the correct instruction is `delay`.
circuit.delay(1e-6, qr, unit="s")

# Apply an RX rotation of approximately π radians
circuit.rx(3.1416, qr)

# Execute the circuit on the statevector simulator
backend = Aer.get_backend("statevector_simulator")
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

