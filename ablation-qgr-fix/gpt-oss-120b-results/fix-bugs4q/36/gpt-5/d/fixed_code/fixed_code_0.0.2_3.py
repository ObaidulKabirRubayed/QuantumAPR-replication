from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Create a quantum register with a single qubit
qubit = QuantumRegister(1, "qubit")
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (wait) – the Delay instruction is supported by simulators.
# The duration is expressed in "dt" units; using 1 as a placeholder for a short delay.
circuit.delay(1, qubit)

# Apply an Rx rotation of π radians
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend("statevector_simulator")
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

