from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector() # Save initial state
q1.h(0)
q1.save_statevector('statevector_1') # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector('statevector_2') # Save state after CNOT (also a final state)
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()
statevector_1 = result.data(0)['statevector_1']
statevector_2 = result.data(0)['statevector_2']

