from qiskit import *
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.h(0)
q1.cx(0, 1)

backend = AerSimulator(method='statevector')
job = backend.run(q1, shots=1024)
statevectors = job.result().data()['saved_statevector']

