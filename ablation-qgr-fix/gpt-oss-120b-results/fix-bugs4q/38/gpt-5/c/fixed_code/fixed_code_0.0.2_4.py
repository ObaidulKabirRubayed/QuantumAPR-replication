from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save the statevector at three different moments, each with a unique label
qc.save_statevector(label="sv_initial")   # before any gates
qc.h(0)                                   # apply Hadamard on qubit‑0
qc.save_statevector(label="sv_after_h") # after Hadamard
qc.cx(0, 1)                               # apply CNOT
qc.save_statevector(label="sv_final")   # after CNOT (final state)

# Run the circuit on the Aer simulator
backend = Aer.get_backend("aer_simulator")
job = execute(qc, backend=backend, shots=1)
result = job.result()

# Retrieve the three saved statevectors from the snapshot data
snapshots = result.data()["snapshots"]
statevectors = {
    "initial": snapshots["sv_initial"]["statevector"],
    "after_h": snapshots["sv_after_h"]["statevector"],
    "final": snapshots["sv_final"]["statevector"],
}

# Example: print the final statevector
print("Final statevector:", statevectors["final"])

