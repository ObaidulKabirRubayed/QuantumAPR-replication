from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at three different points using distinct labels
q1.save_statevector(label="sv_initial")   # Before any gates
q1.h(0)                                   # Apply Hadamard on qubit 0
q1.save_statevector(label="sv_after_h")   # After Hadamard
q1.cx(0, 1)                               # Apply CNOT
q1.save_statevector(label="sv_final")     # After CNOT (final state)

# Use the Aer statevector simulator
backend = Aer.get_backend("aer_simulator")
backend.set_options(method="statevector")  # Ensure statevector method is used

# Run the simulation
job = execute(q1, backend=backend, shots=1)
result = job.result()

# Extract the saved statevectors from the snapshot data
snapshots = result.data()["snapshots"]["statevector"]
statevectors = [snap["snapshot"] for snap in snapshots]

# statevectors now contains the three saved statevectors in order:
# [sv_initial, sv_after_h, sv_final]
print(statevectors)

