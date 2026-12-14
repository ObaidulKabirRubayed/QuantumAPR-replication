from qiskit import QuantumCircuit, Aer, execute
from qiskit.providers.aer.library import *

q1 = QuantumCircuit(2)
q1.save_statevector(label='initial')  # Save initial state with a label
q1.h(0)
q1.save_statevector(label='after_hadamard')  # Save state after Hadamard with a label
q1.cx(0, 1)
q1.save_statevector(label='after_cnot')  # Save state after CNOT (also a final state) with a label

job = execute(q1, backend=Aer.get_backend('aer_simulator'), shots=1)
result = job.result()

# Retrieve state vectors using the labels
initial_statevector = result.get_statevector(q1, label='initial')
after_hadamard_statevector = result.get_statevector(q1, label='after_hadamard')
after_cnot_statevector = result.get_statevector(q1, label='after_cnot')

print("Initial Statevector:", initial_statevector)
print("Statevector after Hadamard:", after_hadamard_statevector)
print("Statevector after CNOT:", after_cnot_statevector)

