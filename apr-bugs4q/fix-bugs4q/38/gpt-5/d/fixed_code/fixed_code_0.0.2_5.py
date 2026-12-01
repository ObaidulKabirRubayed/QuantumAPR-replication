from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

# Build circuit and save multiple statevectors with unique labels
qc = QuantumCircuit(2)
qc.save_statevector(label='sv_init')       # Save initial state
qc.h(0)
qc.save_statevector(label='sv_after_h')    # Save state after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='sv_after_cx')   # Save state after CNOT

# Run on Aer simulator
sim = Aer.get_backend('aer_simulator')
qc_t = transpile(qc, sim)
result = sim.run(qc_t).result()

# Retrieve all saved statevectors by their labels
statevectors = {
    'init': result.data(0)['sv_init'],
    'after_h': result.data(0)['sv_after_h'],
    'after_cx': result.data(0)['sv_after_cx'],
}

