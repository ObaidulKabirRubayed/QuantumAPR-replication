from qiskit import QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save the statevector at several points.  A label is required for each snapshot.
qc.save_statevector(label="sv_initial")   # before any gates
qc.h(0)
qc.save_statevector(label="sv_after_h")   # after Hadamard
qc.cx(0, 1)
qc.save_statevector(label="sv_final")    # after CNOT (final state)

# Use the AerSimulator backend (no shots needed for statevector snapshots)
simulator = AerSimulator()
job = execute(qc, backend=simulator)

# Retrieve the saved statevectors from the snapshot data
result = job.result()
snapshots = result.data()["snapshots"]["statevector"]
statevectors = {
    "initial": snapshots["sv_initial"][0],
    "after_h": snapshots["sv_after_h"][0],
    "final": snapshots["sv_final"][0],
}

# Optional: print the final statevector
print("Final statevector:", statevectors["final"])

