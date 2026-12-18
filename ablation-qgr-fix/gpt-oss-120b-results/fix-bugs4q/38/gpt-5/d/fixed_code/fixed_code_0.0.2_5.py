# Import only the required classes/functions
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# Build the circuit and insert state‑vector snapshots
qc = QuantumCircuit(2)
qc.save_statevector(label="sv_initial")   # initial state
qc.h(0)
qc.save_statevector(label="sv_after_h")   # after Hadamard
qc.cx(0, 1)
qc.save_statevector(label="sv_final")     # after CNOT (final state)

# Run the circuit on the Aer statevector simulator
backend = AerSimulator()
result = backend.run(qc).result()

# Retrieve the saved statevectors
statevectors = {
    "initial": result.data()["sv_initial"]["statevector"],
    "after_h": result.data()["sv_after_h"]["statevector"],
    "final": result.data()["sv_final"]["statevector"],
}

