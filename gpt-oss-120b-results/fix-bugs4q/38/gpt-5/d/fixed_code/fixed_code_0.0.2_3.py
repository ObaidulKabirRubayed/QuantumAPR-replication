from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator

# ----- Build the circuit ----------------------------------------------------
qc = QuantumCircuit(2)

# Save the statevector at three different points.  Labels are required so we
# can retrieve each snapshot later.
qc.save_statevector(label="sv_initial")   # before any gate
qc.h(0)                                   # Hadamard on qubit 0
qc.save_statevector(label="sv_after_h")  # after Hadamard
qc.cx(0, 1)                               # CNOT
qc.save_statevector(label="sv_final")    # final state

# ----- Execute on the statevector simulator ---------------------------------
# The AerSimulator must be configured to use the statevector method; no shots
# are needed because we are not performing measurements.
simulator = AerSimulator(method="statevector")
result = simulator.run(qc).result()

# ----- Retrieve the saved statevectors ---------------------------------------
statevectors = {
    "initial": result.data()["sv_initial"],
    "after_hadamard": result.data()["sv_after_h"],
    "final": result.data()["sv_final"],
}

# Example: print the final statevector
print("Final statevector:", statevectors["final"])

