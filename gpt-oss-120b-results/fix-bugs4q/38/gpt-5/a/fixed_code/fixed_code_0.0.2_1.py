from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Create a 2‑qubit circuit and store intermediate statevectors
q1 = QuantumCircuit(2)
q1.save_statevector()          # initial state
q1.h(0)
q1.save_statevector()          # after Hadamard
q1.cx(0, 1)
q1.save_statevector()          # after CNOT (final state)

# Use the AerSimulator backend (the modern import for Aer)
backend = AerSimulator()
job = backend.run(q1, shots=1024)

# Retrieve the final statevector
result = job.result()
statevectors = result.get_statevector()

