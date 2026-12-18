from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

# Define a quantum register with one qubit
qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply an X gate
circuit.x(qubit)

# Insert a delay (idle) instead of the unsupported 'wait' gate.
# The delay duration is given in integer "dt" units (here we use 1 dt).
circuit.delay(1, qubit)   # replaces circuit.wait(1e-6, qubit)

# Apply an Rx rotation
circuit.rx(3.1416, qubit)

# Run the circuit on the statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

