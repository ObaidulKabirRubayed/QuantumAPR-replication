from qiskit import QuantumCircuit, Aer, execute

# Use the Aer statevector simulator
backend = Aer.get_backend('aer_simulator')
backend.set_options(method='statevector')  # ensure statevector method is used

# Build the circuit and save the statevector at several points
qc = QuantumCircuit(2)
qc.save_statevector(label='initial')      # save initial state
qc.h(0)
qc.save_statevector(label='after_h')      # save after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='final')        # save after CNOT (final state)

# Run the circuit
job = execute(qc, backend=backend)
result = job.result()

# Retrieve all saved statevectors using their labels
snapshots = result.data()['snapshots']['statevector']
# Convert the snapshots dict (label -> [statevector]) into a more convenient form
statevectors = {label: sv_list[0] for label, sv_list in snapshots.items()}

print(statevectors)

