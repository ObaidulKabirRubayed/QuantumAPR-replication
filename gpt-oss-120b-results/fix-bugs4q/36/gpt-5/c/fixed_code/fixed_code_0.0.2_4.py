from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with a single qubit
qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

# Apply an X gate, a short idle (delay) and an Rx gate
circuit.x(qubit)
circuit.delay(1e-6, qubit)          # replaced the non‑existent .wait() with .delay()
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend("statevector_simulator")
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

