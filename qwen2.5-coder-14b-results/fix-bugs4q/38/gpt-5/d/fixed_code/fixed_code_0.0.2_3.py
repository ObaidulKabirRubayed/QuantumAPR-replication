from qiskit import QuantumCircuit, Aer, execute

# Create a quantum circuit with 2 qubits
q1 = QuantumCircuit(2)

# Save initial state
q1.save_statevector(label='initial')

# Apply Hadamard gate to the first qubit
q1.h(0)
# Save state after Hadamard
q1.save_statevector(label='after_hadamard')

# Apply CNOT gate with the first qubit as control and the second as target
q1.cx(0, 1)
# Save state after CNOT (also a final state)
q1.save_statevector(label='final')

# Execute the circuit using Aer's qasm_simulator
backend = Aer.get_backend('aer_simulator')
job = execute(q1, backend=backend, shots=1024, memory=True)

# Retrieve and print the state vectors
result = job.result()
statevectors = result.get_statevector(q1)
print(statevectors)

