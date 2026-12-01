from qiskit import QuantumRegister, QuantumCircuit, Aer, execute

qubit = QuantumRegister(1, 'qubit')
circuit = QuantumCircuit(qubit)

# Apply gates
circuit.x(qubit[0])

# "wait" is not a supported circuit instruction. Use a barrier (no-op for simulators)
# to mark a separation point in the circuit. If an actual time delay is needed for
# noise/scheduling, use circuit.delay(...), but note many unitary/statevector sims
# treat it as a no-op or may not support it.
circuit.barrier(qubit)

circuit.rx(3.1416, qubit[0])

backend = Aer.get_backend('statevector_simulator')
job = execute(circuit, backend)
result = job.result()
outputstate = result.get_statevector(circuit, decimals=3)
print(outputstate)

