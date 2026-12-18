from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save the statevector at three different points, each with a unique label
qc.save_statevector(label="sv_initial")
qc.h(0)
qc.save_statevector(label="sv_after_h")
qc.cx(0, 1)
qc.save_statevector(label="sv_final")

# Use the Aer statevector simulator
simulator = AerSimulator()

# Transpile the circuit for the simulator (required for AerSimulator)
compiled_circ = transpile(qc, simulator)

# Run the simulation (only one shot is needed for statevector snapshots)
result = simulator.run(compiled_circ, shots=1).result()

# Extract the saved statevectors from the snapshot data
statevectors = {
    "initial": result.data()["snapshots"]["statevector"]["sv_initial"][0],
    "after_h": result.data()["snapshots"]["statevector"]["sv_after_h"][0],
    "final": result.data()["snapshots"]["statevector"]["sv_final"][0],
}

# statevectors now holds the three saved statevectors
print(statevectors)

