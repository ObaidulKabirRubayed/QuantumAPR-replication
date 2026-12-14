from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector('state1') # Save initial state
q1.h(0)
q1.save_statevector('state2') # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector('state3') # Save state after CNOT (also a final state)
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()
statevectors = [result.get_statevector(label) for label in ['state1', 'state2', 'state3']]

