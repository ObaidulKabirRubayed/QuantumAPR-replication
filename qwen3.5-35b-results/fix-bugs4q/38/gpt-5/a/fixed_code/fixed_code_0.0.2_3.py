from qiskit import QuantumCircuit, execute
from qiskit_aer import Aer

q1 = QuantumCircuit(2)
q1.save_statevector() # Save initial state
q1.h(0)
q1.save_statevector() # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector() # Save state after CNOT (also a final state)
backend = Aer.get_backend('aer_simulator')
job = execute(q1, backend=backend, shots=1024)
statevectors = job.result().get_statevector()

