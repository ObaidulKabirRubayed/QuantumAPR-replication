from qiskit import *
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector("initial_state")  # Save initial state
q1.h(0)
q1.save_statevector("after_hadamard")  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector("after_cnot")  # Save state after CNOT (also a final state)
job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1024)
statevectors = {name: job.result().get_statevector(name) for name in ["initial_state", "after_hadamard", "after_cnot"]}

