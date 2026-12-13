from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector()  # Save initial state
q1.h(0)
q1.save_statevector('statevector1')  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector('statevector2')  # Save state after CNOT (also a final state)
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
result = job.result()
statevector1 = result.get_statevector(q1, decimals=10)
statevector2 = result.get_statevector(q1, decimals=10)

