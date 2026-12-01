from qiskit import Aer, QuantumCircuit

q1 = QuantumCircuit(2)
q1.save_statevector(label="sv_init")        # Save initial state
q1.h(0)
q1.save_statevector(label="sv_after_h")     # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label="sv_after_cx")    # Save state after CNOT (final state)

backend = Aer.get_backend('aer_simulator')
job = backend.run(q1, shots=1024)

# Retrieve all saved statevectors by their labels
statevectors = job.result().data(0)  # dict: {'sv_init': ..., 'sv_after_h': ..., 'sv_after_cx': ...}

