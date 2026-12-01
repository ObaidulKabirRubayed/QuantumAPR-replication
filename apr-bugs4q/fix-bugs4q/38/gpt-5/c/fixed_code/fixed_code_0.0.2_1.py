from qiskit import QuantumCircuit, Aer, execute
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')       # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')    # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')   # Save state after CNOT (final state)

backend = Aer.get_backend('aer_simulator')
job = execute(q1, backend=backend)

result = job.result()
data = result.data(0)  # Data dict for the single circuit
statevectors = [data['sv_init'], data['sv_after_h'], data['sv_after_cx']]

