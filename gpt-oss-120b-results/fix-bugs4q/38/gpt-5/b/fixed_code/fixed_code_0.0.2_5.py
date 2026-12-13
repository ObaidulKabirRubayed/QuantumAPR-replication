from qiskit import QuantumCircuit, Aer, transpile, execute

# Create a quantum circuit with two qubits
qc = QuantumCircuit(2)

# Save the statevector after each important step using unique labels
qc.save_statevector(label="sv_initial")   # Initial state
qc.h(0)                                   # Apply Hadamard on qubit 0
qc.save_statevector(label="sv_after_h")   # After Hadamard
qc.cx(0, 1)                               # Apply CNOT
qc.save_statevector(label="sv_final")     # After CNOT (final state)

# Use the AerSimulator backend
backend = Aer.get_backend("aer_simulator")
# Transpile the circuit for the simulator (optional but recommended)
transpiled_qc = transpile(qc, backend)

# Execute the circuit
job = backend.run(transpiled_qc, shots=1024)

# Retrieve the result and extract the saved statevectors
result = job.result()
statevectors = {
    "initial": result.data(0)["sv_initial"],
    "after_h": result.data(0)["sv_after_h"],
    "final": result.data(0)["sv_final"],
}

# Example: print the statevectors
for name, sv in statevectors.items():
    print(f"{name} statevector: {sv}")

