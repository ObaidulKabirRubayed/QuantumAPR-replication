from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at three different points using distinct labels.
# The default label is "statevector"; using it more than once causes a duplicate‑key error.
q1.save_statevector(label="sv_initial")   # before any gates
q1.h(0)
q1.save_statevector(label="sv_after_h")   # after Hadamard on qubit 0
q1.cx(0, 1)
q1.save_statevector(label="sv_final")     # after CNOT (final state)

# Run the circuit on the Aer simulator.
backend = Aer.get_backend("aer_simulator")
job = execute(q1, backend=backend, shots=1)   # shots=1 is sufficient for statevector snapshots
result = job.result()

# Extract the saved statevectors.  They are stored under the "snapshots" entry.
snapshots = result.data()["snapshots"]["statevector"]
statevectors = {label: snapshots[label][0] for label in snapshots}

# statevectors now contains three entries:
#   "sv_initial", "sv_after_h", and "sv_final"
print(statevectors)

