from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save statevectors at different points in the circuit
qc.save_statevector(label="sv_initial")
qc.h(0)
qc.save_statevector(label="sv_after_h")
qc.cx(0, 1)
qc.save_statevector(label="sv_final")

# Run the circuit on the AerSimulator
sim = AerSimulator()
result = sim.run(qc).result()

# Extract the saved statevectors from the snapshot data
snapshots = result.data()["snapshots"]["statevector"]
statevectors = {
    "initial": snapshots["sv_initial"][0],
    "after_h": snapshots["sv_after_h"][0],
    "final": snapshots["sv_final"][0],
}

