from qiskit import QuantumCircuit, Aer, execute

# Use the Aer simulator backend
backend = Aer.get_backend('aer_simulator')

# Build the circuit
q1 = QuantumCircuit(2)

# Save the initial statevector with a unique label
q1.save_statevector(label='init')
# Apply Hadamard and save the intermediate statevector
q1.h(0)
q1.save_statevector(label='after_h')
# Apply CNOT and save the final statevector
q1.cx(0, 1)
q1.save_statevector(label='after_cnot')

# Execute the circuit (no shots are needed for statevector data)
job = execute(q1, backend=backend, shots=0)

# Retrieve the saved statevectors from the result
result = job.result()
statevectors = {
    'init': result.data(0)['init'],
    'after_h': result.data(0)['after_h'],
    'after_cnot': result.data(0)['after_cnot'],
}

