from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.providers.aer.library import save_statevector  # ensures save methods are registered

# Build circuit and save multiple snapshots with unique labels
qc = QuantumCircuit(2)
qc.save_statevector(label='sv_init')       # Save initial state
qc.h(0)
qc.save_statevector(label='sv_after_h')    # Save state after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='sv_after_cx')   # Save state after CNOT (final state)

# Run on Aer simulator
sim = AerSimulator()
qc_compiled = transpile(qc, sim)
result = sim.run(qc_compiled).result()

# Retrieve all saved statevectors by their labels
data = result.data(0)
statevectors = [data['sv_init'], data['sv_after_h'], data['sv_after_cx']]

