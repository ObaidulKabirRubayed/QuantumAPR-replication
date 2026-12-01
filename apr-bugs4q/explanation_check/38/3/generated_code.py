from qiskit import QuantumCircuit
from qiskit.providers.aer import Aer

q1 = QuantumCircuit(2)
q1.save_statevector(label='initial')  # Save initial state
q1.h(0)
q1.save_statevector(label='after_h')  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='after_cx')  # Save state after CNOT (final state)

backend = Aer.get_backend('aer_simulator')
job = backend.run(q1)  # execute(q1, backend=backend) also works
result = job.result()

# Retrieve all saved statevectors by their labels
data = result.data(0)  # first (and only) circuit's data
statevectors = [data['initial'], data['after_h'], data['after_cx']]

