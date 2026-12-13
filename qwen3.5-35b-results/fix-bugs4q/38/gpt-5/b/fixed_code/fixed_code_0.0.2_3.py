from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector(label='initial') # Save initial state
q1.h(0)
q1.save_statevector(label='after_h') # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='final') # Save state after CNOT (also a final state)
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
statevectors = job.result().get_statevector(key='final')

