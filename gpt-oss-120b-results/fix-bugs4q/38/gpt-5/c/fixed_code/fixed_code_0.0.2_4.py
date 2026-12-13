from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save the initial statevector with a unique label
qc.save_statevector(label="sv_initial")

# Apply a Hadamard gate and save the intermediate statevector
qc.h(0)
qc.save_statevector(label="sv_after_h")

# Apply a CNOT gate and save the final statevector
qc.cx(0, 1)
qc.save_statevector(label="sv_final")

# Run the circuit on the Aer simulator
backend = Aer.get_backend("aer_simulator")
job = execute(qc, backend=backend, shots=1)
result = job.result()

# Extract the saved statevectors from the snapshot data
snapshots = result.data(0)["snapshots"]
statevectors = {
    "initial": snapshots["statevector"]["sv_initial"][0]["statevector"],
    "after_h": snapshots["statevector"]["sv_after_h"][0]["statevector"],
    "final":   snapshots["statevector"]["sv_final"][0]["statevector"],
}
print(statevectors)

