from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build circuit and save statevectors at multiple points with unique labels
q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')   # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')  # Save state after CNOT (final state)

# Use AerSimulator in statevector mode and run (execute() is deprecated/removed)
sim = AerSimulator(method='statevector')
q1_t = transpile(q1, sim)
result = sim.run(q1_t).result()

# Retrieve the saved statevectors from the result data by their labels
data = result.data(0)
statevectors = [data['sv_init'], data['sv_after_h'], data['sv_after_cx']]

