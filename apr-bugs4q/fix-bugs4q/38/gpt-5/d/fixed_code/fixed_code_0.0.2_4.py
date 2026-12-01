from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')  # Save initial state
q1.h(0)
q1.save_statevector(label='sv_h')     # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_cx')    # Save state after CNOT (also final state)

backend = AerSimulator(method='statevector')
result = backend.run(q1).result()
data = result.data(0)

# A list of the saved statevectors in execution order
statevectors = [data['sv_init'], data['sv_h'], data['sv_cx']]

