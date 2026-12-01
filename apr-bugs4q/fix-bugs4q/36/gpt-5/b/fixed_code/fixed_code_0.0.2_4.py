from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit)
# Use the modern 'delay' instruction instead of the removed 'wait' gate.
circuit.delay(1, qubit, unit='us')
circuit.rx(3.1416, qubit)

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

