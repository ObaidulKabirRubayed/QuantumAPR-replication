from qiskit import *
from qiskit.providers.aer.library import *

# Build circuit and save statevectors at multiple points with unique labels
q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')        # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')     # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')    # Save state after CNOT (final)

# Run simulation
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()

# Retrieve saved statevectors by their labels
statevectors = [
    result.data(0)['sv_init'],
    result.data(0)['sv_after_h'],
    result.data(0)['sv_after_cx']
]

