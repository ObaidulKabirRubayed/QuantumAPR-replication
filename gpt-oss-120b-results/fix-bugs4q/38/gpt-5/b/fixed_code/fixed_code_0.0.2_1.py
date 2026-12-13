from qiskit import QuantumCircuit, Aer, execute

# Use the Aer simulator backend
sim = Aer.get_backend('aer_simulator')

# Build the circuit and give each saved state a unique label
qc = QuantumCircuit(2)
qc.save_statevector(label='init')          # Save initial state
qc.h(0)
qc.save_statevector(label='after_h')       # Save state after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='final')         # Save state after CNOT (final state)

# Execute the circuit
job = execute(qc, backend=sim, shots=1)
result = job.result()

# Retrieve each labelled statevector
statevectors = {
    'init': result.get_statevector('init'),
    'after_h': result.get_statevector('after_h'),
    'final': result.get_statevector('final')
}

print(statevectors)

