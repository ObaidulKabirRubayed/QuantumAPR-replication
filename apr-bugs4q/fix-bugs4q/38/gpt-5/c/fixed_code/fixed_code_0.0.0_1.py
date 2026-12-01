from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import Aer

q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')  # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')  # Save state after CNOT (final state)

backend = Aer.get_backend('aer_simulator')
compiled = transpile(q1, backend)
job = backend.run(compiled)

result = job.result()
data = result.data(0)  # Retrieve all saved data for the circuit
statevectors = [data['sv_init'], data['sv_after_h'], data['sv_after_cx']]

