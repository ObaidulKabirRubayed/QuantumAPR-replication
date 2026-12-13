from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# ----------------------------------------------------------------------
# Build a circuit and insert snapshots (save_statevector) at the desired points.
# Each snapshot is given a label so we can retrieve its statevector later.
# ----------------------------------------------------------------------
qc = QuantumCircuit(2)
qc.save_statevector(label="initial")   # snapshot before any gate
qc.h(0)
qc.save_statevector(label="after_h")   # snapshot after the Hadamard
qc.cx(0, 1)
qc.save_statevector(label="final")    # snapshot after the CNOT (final state)

# ----------------------------------------------------------------------
# Use the AerSimulator (state‑vector capable) and run the circuit.
# No explicit `shots` argument is needed because snapshots work with the
# state‑vector method.  The simulator automatically chooses the appropriate
# method when snapshots are present.
# ----------------------------------------------------------------------
backend = AerSimulator()
t_qc = transpile(qc, backend)          # transpile for the Aer backend
result = backend.run(t_qc).result()

# ----------------------------------------------------------------------
# Extract the saved statevectors.  They are stored under the
# `snapshots['statevector']` key, ordered by the order the snapshots
# appeared in the circuit.
# ----------------------------------------------------------------------
statevectors = result.data()["snapshots"]["statevector"]
print("Saved statevectors (initial, after H, final):")
for label, sv in zip(["initial", "after_h", "final"], statevectors):
    print(f"{label}: {sv}")

