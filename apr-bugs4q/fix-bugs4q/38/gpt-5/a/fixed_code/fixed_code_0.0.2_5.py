from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')        # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')     # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')    # Save state after CNOT (also final state)

job = execute(q1, backend=Aer.get_backend('aer_simulator'))
result = job.result()
data = result.data(0)  # Access saved data by labels
statevectors = [
    data['sv_init'],
    data['sv_after_h'],
    data['sv_after_cx']
]

