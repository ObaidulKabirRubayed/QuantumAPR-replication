from qiskit import QuantumRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

circuit.x(qubit)
# Use delay (timing instruction) instead of the deprecated/unsupported wait
circuit.delay(1e-6, qubit, unit='s')
circuit.rx(3.1416, qubit)

# Use AerSimulator which supports the delay instruction
backend = AerSimulator(method='statevector')

# Save the statevector so it can be retrieved from the simulator result
circuit.save_statevector()

compiled = transpile(circuit, backend)
job = backend.run(compiled)
result = job.result()
outputstate = result.get_statevector(compiled, decimals=3)
print(outputstate)

