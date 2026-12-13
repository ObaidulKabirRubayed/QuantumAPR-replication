from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save the statevector at three different points using distinct labels
qc.save_statevector(label="sv_initial")   # before any gate
qc.h(0)                                   # Hadamard on qubit 0
qc.save_statevector(label="sv_after_h")  # after Hadamard
qc.cx(0, 1)                               # CNOT
qc.save_statevector(label="sv_final")    # after CNOT (final state)

# Execute the circuit on the Aer simulator (no measurement needed)
backend = Aer.get_backend("aer_simulator")
job = execute(qc, backend=backend, shots=0)
result = job.result()

# Retrieve the saved statevectors from the snapshot data
snapshots = result.data(0)["snapshots"]["statevector"]
statevector_initial = snapshots["sv_initial"][0]
statevector_after_h = snapshots["sv_after_h"][0]
statevector_final = snapshots["sv_final"][0]

# Example: print the three statevectors
print("Initial statevector:", statevector_initial)
print("After Hadamard:", statevector_after_h)
print("Final statevector:", statevector_final)

