from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector() # Save initial state
q1.h(0)
q1.save_statevector() # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector() # Save state after CNOT (also a final state)

# Execute the circuit
simulator = Aer.get_backend('aer_simulator')
job = execute(q1, simulator, shots=1024)

# Retrieve the statevectors
result = job.result()
statevectors = result.get_statevector(q1)

