from qiskit import *
from qiskit.providers.aer.library import *

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at three different points with unique labels
q1.save_statevector(label="sv_initial")   # initial state
q1.h(0)
q1.save_statevector(label="sv_after_h")   # after Hadamard
q1.cx(0, 1)
q1.save_statevector(label="sv_final")     # after CNOT (final state)

# Execute the circuit on the Aer simulator
backend = Aer.get_backend("aer_simulator")
job = execute(q1, backend=backend, shots=1)

# Retrieve all saved statevectors from the snapshot results
result = job.result()
statevectors = result.data()["snapshots"]["statevector"]

print(statevectors)   # {'sv_initial': [array(... )], 'sv_after_h': [...], 'sv_final': [...]}

