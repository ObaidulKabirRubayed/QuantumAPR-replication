from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# ----------------------------------------------------------------------
# Build a circuit that saves the statevector at three different points.
# ----------------------------------------------------------------------
qc = QuantumCircuit(2)

# Save the initial state (|00⟩)
qc.save_statevector(label="sv_initial")

# Apply a Hadamard on qubit 0 and save the state
qc.h(0)
qc.save_statevector(label="sv_after_h")

# Apply a CNOT and save the final state
qc.cx(0, 1)
qc.save_statevector(label="sv_final")

# ----------------------------------------------------------------------
# Run the circuit on the Aer simulator.  The simulator must be used
# (not `execute` with an arbitrary backend) because the ``save_statevector``
# instruction is a *snapshot* that is only understood by the AerSimulator.
# ----------------------------------------------------------------------
simulator = AerSimulator()

# Transpile the circuit for the simulator (optional but recommended)
transpiled_qc = transpile(qc, simulator)

# Execute the circuit
result = simulator.run(transpiled_qc).result()

# ----------------------------------------------------------------------
# Retrieve the saved statevectors.  Snapshots are stored in the
# ``snapshots`` entry of the result data, keyed by the label we gave each
# ``save_statevector`` call.
# ----------------------------------------------------------------------
snapshots = result.data()["snapshots"]["statevector"]
statevector_initial = snapshots["sv_initial"]
statevector_after_h = snapshots["sv_after_h"]
statevector_final   = snapshots["sv_final"]

# If you also want the final statevector (without using snapshots) you can
# call ``result.get_statevector()`` – it will be identical to ``statevector_final``.

