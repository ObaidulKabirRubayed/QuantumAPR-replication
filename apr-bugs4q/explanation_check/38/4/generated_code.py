from qiskit import QuantumCircuit, Aer, execute
from qiskit.providers.aer.library import save_statevector  # registers save_statevector on QuantumCircuit

q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')       # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')    # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')   # Save state after CNOT (also final state)

job = execute(q1, backend=Aer.get_backend('aer_simulator'))
result = job.result()
statevectors = result.data(q1)  # dict with keys: 'sv_init', 'sv_after_h', 'sv_after_cx'

