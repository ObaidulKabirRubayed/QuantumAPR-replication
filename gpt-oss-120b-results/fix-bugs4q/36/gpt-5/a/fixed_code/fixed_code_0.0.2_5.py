from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with one qubit
qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Use the supported `delay` instruction instead of the deprecated `wait`.
# The `delay` instruction is ignored by the statevector simulator (acts like an
# identity) but is a valid gate for all back‑ends.
circuit.delay(1, qubit)  # duration = 1 dt (the unit defaults to 'dt')

# Apply an RX rotation
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend("statevector_simulator")
job = execute(circuit, backend)
result = job.result()

# Retrieve and print the statevector
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

