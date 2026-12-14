from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector() # Save initial state
q1.h(0)
q1.save_statevector() # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector() # Save state after CNOT (also a final state)

# Execute the circuit and get the statevectors
backend = Aer.get_backend('aer_simulator')
qobj = assemble(q1, backend=backend)
result = backend.run(qobj).result()
statevectors = result.get_statevector(q1)

