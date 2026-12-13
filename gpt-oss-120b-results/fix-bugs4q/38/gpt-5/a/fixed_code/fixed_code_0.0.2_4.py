from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at three different points using labelled snapshots
q1.save_statevector(label="initial")   # before any gate
q1.h(0)
q1.save_statevector(label="hadamard") # after Hadamard on qubit 0
q1.cx(0, 1)
q1.save_statevector(label="final")    # after CNOT (final state)

# Run the circuit on the Aer statevector simulator
simulator = AerSimulator(method="statevector")
result = simulator.run(q1).result()

# Retrieve all saved statevectors as a dictionary keyed by the snapshot labels
statevectors = result.data()["snapshots"]["statevector"]
print(statevectors)

