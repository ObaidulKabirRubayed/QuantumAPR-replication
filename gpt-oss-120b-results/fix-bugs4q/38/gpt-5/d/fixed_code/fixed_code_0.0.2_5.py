from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Create a 2‑qubit circuit
q1 = QuantumCircuit(2)

# Save the statevector at three different points using distinct labels
q1.save_statevector(label="init")        # before any gate
q1.h(0)
q1.save_statevector(label="after_h")    # after Hadamard on qubit 0
q1.cx(0, 1)
q1.save_statevector(label="final")      # after CNOT (final state)

# Use the statevector‑method Aer simulator (shots are not required for snapshots)
backend = AerSimulator(method="statevector")
job = backend.run(q1)
result = job.result()

# Retrieve the saved statevectors from the result
statevector_init = result.data()["init"]
statevector_after_h = result.data()["after_h"]
statevector_final = result.data()["final"]

# (Optional) Print them to verify
print("Initial statevector :", statevector_init)
print("After Hadamard     :", statevector_after_h)
print("Final statevector  :", statevector_final)

