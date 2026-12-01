from qiskit import QuantumCircuit, Aer, execute

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label='init')         # Save initial state
qc.h(0)
qc.save_statevector(label='after_h')      # Save state after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='after_cx')     # Save state after CNOT (final state)

# Run on Aer simulator
backend = Aer.get_backend('aer_simulator')
job = execute(qc, backend=backend)

# Collect all saved statevectors
result = job.result()
data = result.data(0)  # data for the only circuit
statevectors = [data['init'], data['after_h'], data['after_cx']]

