from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at three different points using distinct labels
q1.save_statevector(label="sv_initial")   # before any gate
q1.h(0)
q1.save_statevector(label="sv_after_h")   # after the Hadamard
q1.cx(0, 1)
q1.save_statevector(label="sv_final")     # after the CNOT (final state)

# Run the circuit on the Aer statevector simulator
backend = Aer.get_backend("aer_simulator")
job = execute(q1, backend=backend, shots=1024)

# Extract the saved statevectors from the result
result = job.result()
statevectors = {
    "initial": result.data(0)["sv_initial"],
    "after_h": result.data(0)["sv_after_h"],
    "final": result.data(0)["sv_final"],
}
print(statevectors)

