from qiskit import QuantumCircuit, execute
from qiskit_aer import AerSimulator

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at several points (optional labels for clarity)
q1.save_statevector(label="initial")
q1.h(0)
q1.save_statevector(label="after_h")
q1.cx(0, 1)
q1.save_statevector(label="final")   # final state

# Use the Aer statevector simulator (no shots needed for statevector snapshots)
backend = AerSimulator(method="statevector")
job = execute(q1, backend=backend)
result = job.result()

# Retrieve the final statevector (or any snapshot via result.data())
final_statevector = result.get_statevector()
print(final_statevector)

