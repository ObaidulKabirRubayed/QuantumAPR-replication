from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

q1 = QuantumCircuit(2)
q1.save_statevector(label='sv_init')  # Save initial state
q1.h(0)
q1.save_statevector(label='sv_after_h')  # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='sv_after_cx')  # Save state after CNOT (also a final state)

backend = AerSimulator()
q1 = transpile(q1, backend)
result = backend.run(q1, shots=1024).result()

statevectors = {
    'sv_init': result.data(0)['sv_init'],
    'sv_after_h': result.data(0)['sv_after_h'],
    'sv_after_cx': result.data(0)['sv_after_cx'],
}


