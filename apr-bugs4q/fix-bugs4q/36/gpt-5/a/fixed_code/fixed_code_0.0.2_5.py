from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply gates
circuit.x(qubit)
# Replace unsupported 'wait' with a no-op that is supported by simulators
circuit.barrier(qubit)
circuit.rx(3.1416, qubit)

# Simulate
backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

