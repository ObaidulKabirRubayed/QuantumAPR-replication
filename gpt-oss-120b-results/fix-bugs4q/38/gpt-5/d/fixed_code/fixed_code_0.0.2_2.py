from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# ----------------------------------------------------------------------
# Build a circuit and store the statevector at three different points.
# Each call to `save_statevector` receives a unique label so the snapshots
# can be retrieved later.
# ----------------------------------------------------------------------
qc = QuantumCircuit(2)
qc.save_statevector(label="initial")   # state before any gate
qc.h(0)
qc.save_statevector(label="after_h")   # state after the Hadamard
qc.cx(0, 1)
qc.save_statevector(label="final")     # state after the CNOT

# ----------------------------------------------------------------------
# Use the Aer state‑vector simulator.  The simulator must be configured
# to use the `statevector` method; otherwise a measurement‑based
# simulation would raise an error when snapshots are present.
# ----------------------------------------------------------------------
sim = AerSimulator()
sim.set_options(method="statevector")   # ensure state‑vector simulation

# Run the circuit
job = sim.run(qc)
result = job.result()

# ----------------------------------------------------------------------
# Extract the saved statevectors from the snapshot data.
# Each label maps to a list with a single NumPy array (the statevector).
# ----------------------------------------------------------------------
snapshots = result.data()["snapshots"]["statevector"]
statevectors = {label: snapshots[label][0] for label in snapshots}

# Example: print the three saved statevectors
for name, vec in statevectors.items():
    print(f"{name}: {vec}")

