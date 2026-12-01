from qiskit import QuantumCircuit, Aer, execute

q1 = QuantumCircuit(2)
q1.save_statevector(label='init')          # Save initial state
q1.h(0)
q1.save_statevector(label='after_h')       # Save state after Hadamard
q1.cx(0, 1)
q1.save_statevector(label='after_cx')      # Save state after CNOT (also final state)

backend = Aer.get_backend('aer_simulator')
job = execute(q1, backend=backend, shots=1024)
result = job.result()

# Retrieve all saved statevectors by their unique labels
data = result.data(0)  # only one circuit, index 0
statevectors = {
    'init': data['init'],
    'after_h': data['after_h'],
    'after_cx': data['after_cx']
}

