from qiskit import QuantumCircuit, Aer, execute

# Initialize the Aer simulator
simulator = Aer.get_backend('aer_simulator')

# Create a 2‑qubit circuit and add statevector snapshots with unique labels
qc = QuantumCircuit(2)
qc.save_statevector(label="sv_initial")   # snapshot of the initial state
qc.h(0)
qc.save_statevector(label="sv_after_h")   # after Hadamard on qubit 0
qc.cx(0, 1)
qc.save_statevector(label="sv_final")     # after CNOT (final state)

# Run the circuit on the Aer simulator
job = execute(qc, backend=simulator, shots=1024)
result = job.result()

# Extract the saved statevectors from the snapshot data
snapshots = result.data()["snapshots"]["statevector"]
statevectors = [snap["value"] for snap in snapshots]

# `statevectors` now contains the three saved statevectors in order:
#   sv_initial, sv_after_h, sv_final
print(statevectors)

