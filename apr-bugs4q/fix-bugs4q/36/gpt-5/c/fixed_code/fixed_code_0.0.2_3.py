from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply gates to the single qubit
circuit.x(qubit[0])

# Replace unsupported/removed 'wait' with a no-op barrier (has no effect on statevector)
circuit.barrier(qubit[0])

circuit.rx(3.1416, qubit[0])

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

