from qiskit import QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at several points (labels are optional but helpful)
q1.save_statevector(label="initial")
q1.h(0)
q1.save_statevector(label="after_h")
q1.cx(0, 1)
q1.save_statevector(label="final")

# Use the AerSimulator backend (the modern way to run circuits with snapshot instructions)
backend = AerSimulator()

# Execute the circuit
job = execute(q1, backend=backend, shots=1024)

# Retrieve the final statevector (or any saved snapshot via result.data())
result = job.result()
final_statevector = result.get_statevector()
# If you need the intermediate snapshots:
# snapshots = result.data()["snapshots"]["statevector"]

