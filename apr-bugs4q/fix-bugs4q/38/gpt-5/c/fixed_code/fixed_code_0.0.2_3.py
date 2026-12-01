from qiskit import QuantumCircuit, Aer, execute

q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_initial')  # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')  # Save state after CNOT (final state)

backend = Aer.get_backend('aer_simulator')
job = execute(q1, backend=backend, shots=1)
result = job.result()

# Retrieve all saved statevectors by their unique labels
data = result.data(0)
statevectors = {
    'initial': data['sv_initial'],
    'after_h': data['sv_after_h'],
    'after_cx': data['sv_after_cx']
}

