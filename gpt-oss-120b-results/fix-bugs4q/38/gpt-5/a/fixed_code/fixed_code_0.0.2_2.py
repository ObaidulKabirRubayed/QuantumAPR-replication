from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save the statevector at three different points using labelled snapshots
qc.save_statevector(label="init")          # initial state |00⟩
qc.h(0)                                    # Hadamard on qubit 0
qc.save_statevector(label="after_h")       # state after H
qc.cx(0, 1)                                # CNOT
qc.save_statevector(label="final")         # final state

# Run the circuit on the Aer statevector simulator
sim = AerSimulator(method="statevector")
result = sim.run(qc).result()

# Extract the saved statevectors from the snapshot data
snapshots = result.data()["snapshots"]["statevector"]
state_init = snapshots["init"][0]
state_after_h = snapshots["after_h"][0]
state_final = snapshots["final"][0]

# (Optional) Print the statevectors
print("Initial statevector:", state_init)
print("After Hadamard:", state_after_h)
print("Final statevector:", state_final)

