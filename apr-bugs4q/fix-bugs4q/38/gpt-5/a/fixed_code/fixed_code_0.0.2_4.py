from qiskit import QuantumCircuit
from qiskit_aer import Aer

# Build circuit and save multiple statevectors with unique labels
qc = QuantumCircuit(2)
qc.save_statevector(label='sv_init')         # Save initial state
qc.h(0)
qc.save_statevector(label='sv_after_h')      # Save state after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='sv_after_cx')     # Save state after CNOT (final)

# Run on Aer simulator in statevector mode
backend = Aer.get_backend('aer_simulator')
backend.set_options(method='statevector')
result = backend.run(qc, shots=1024).result()

# Retrieve all saved statevectors as a dict keyed by labels
statevectors = result.data(0)  # {'sv_init': ..., 'sv_after_h': ..., 'sv_after_cx': ...}

