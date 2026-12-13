from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
qc = QuantumCircuit(2)

# Save the initial statevector with a unique label
qc.save_statevector(label="sv_initial")

# Apply a Hadamard gate and save the intermediate statevector
qc.h(0)
qc.save_statevector(label="sv_after_h")

# Apply a CNOT gate and save the final statevector
qc.cx(0, 1)
qc.save_statevector(label="sv_final")

# Execute the circuit on the Aer simulator
backend = Aer.get_backend("aer_simulator")
job = execute(qc, backend=backend, shots=1024)
result = job.result()

# Retrieve each labelled statevector separately
statevectors = {
    "initial": result.get_statevector(label="sv_initial"),
    "after_h": result.get_statevector(label="sv_after_h"),
    "final": result.get_statevector(label="sv_final"),
}

