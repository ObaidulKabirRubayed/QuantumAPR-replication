from qiskit import QuantumCircuit, Aer, execute

# Build circuit and save statevector at multiple points with unique labels
q1 = QuantumCircuit(2)
q1.save_statevector(label='init')        # Save initial state
q1.h(0)
q1.save_statevector(label='after_h')     # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='after_cx')    # Save state after CNOT (final state)

# Run on Aer simulator
backend = Aer.get_backend('aer_simulator')
job = execute(q1, backend=backend, shots=1024)

# Retrieve all saved statevectors by their labels
result = job.result()
data = result.data(0)
statevectors = [data['init'], data['after_h'], data['after_cx']]

