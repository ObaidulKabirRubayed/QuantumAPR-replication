from qiskit import QuantumCircuit, Aer, execute

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at several points, giving each snapshot a unique label
q1.save_statevector(label="init")          # initial state |00>
q1.h(0)
q1.save_statevector(label="after_h")       # after Hadamard on qubit 0
q1.cx(0, 1)
q1.save_statevector(label="after_cnot")    # after CNOT (final state)

# Run the circuit on the Aer simulator
backend = Aer.get_backend("aer_simulator")
job = execute(q1, backend=backend, shots=1)

# Retrieve all saved statevectors from the snapshot data
result = job.result()
snapshots = result.data()["snapshots"]["statevector"]

# `snapshots` is a dict whose keys are the labels we specified above
# Example: print each saved statevector
for label, values in snapshots.items():
    # `values` is a list (one entry per shot); we take the first entry
    print(f"{label}: {values[0]}")

