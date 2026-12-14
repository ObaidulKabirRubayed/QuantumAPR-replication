from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector()  # Save initial state
q1.h(0)
q1.save_statevector()  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector()  # Save state after CNOT (also a final state)

backend = Aer.get_backend('aer_simulator')
shots = 1024
options = {'method': 'statevector'}
job = execute(q1, backend=backend, shots=shots, options=options)
result = job.result()

statevectors = [result.get_statevector(idx) for idx in range(len(q1.save_statevector_instructions))]

