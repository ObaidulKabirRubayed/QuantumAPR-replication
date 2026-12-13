from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector(label='initial_state')  # Save initial state with a label
q1.h(0)
q1.save_statevector(label='state_after_hadamard')  # Save state after Hadamard with a label
q1.cx(0, 1)
q1.save_statevector(label='state_after_cnot')  # Save state after CNOT with a label
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
statevectors = job.result().get_statevector('state_after_cnot')  # Retrieve statevector by label

