from qiskit import QuantumCircuit, Aer, execute

# ----------------------------------------------------------------------
# Build the circuit and store the statevector after each step using
# labelled snapshots.  The AerSimulator must be configured to use the
# statevector method so that the snapshots are recorded correctly.
# ----------------------------------------------------------------------
qc = QuantumCircuit(2)

# Save the initial (|00⟩) state
qc.save_statevector(label="sv_initial")

# Apply a Hadamard on qubit‑0 and save the resulting state
qc.h(0)
qc.save_statevector(label="sv_after_h")

# Apply a CNOT (0 → 1) and save the final state
qc.cx(0, 1)
qc.save_statevector(label="sv_final")

# ----------------------------------------------------------------------
# Run the circuit on the Aer state‑vector simulator.
# ----------------------------------------------------------------------
backend = Aer.get_backend("aer_simulator")
backend.set_options(method="statevector")   # enable state‑vector snapshots
job = execute(qc, backend=backend, shots=1)

# ----------------------------------------------------------------------
# Extract the saved statevectors from the result object.
# They are stored under the `snapshots` dictionary keyed by the label
# supplied to `save_statevector`.
# ----------------------------------------------------------------------
result = job.result()
snapshots = result.data()["snapshots"]["statevector"]
statevectors = {
    "initial": snapshots["sv_initial"][0],
    "after_h": snapshots["sv_after_h"][0],
    "final":   snapshots["sv_final"][0],
}

