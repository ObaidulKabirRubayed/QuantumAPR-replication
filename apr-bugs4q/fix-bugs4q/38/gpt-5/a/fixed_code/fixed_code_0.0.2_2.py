from qiskit import QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

# Build circuit and save statevectors at multiple points
qc = QuantumCircuit(2)
qc.save_statevector(label='init')        # Save initial state
qc.h(0)
qc.save_statevector(label='after_h')     # Save state after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='after_cx')    # Save state after CNOT (final state)

# Use AerSimulator and run the circuit
sim = AerSimulator(method='statevector')
qc_t = transpile(qc, sim)
result = sim.run(qc_t).result()

# Retrieve saved statevectors by their labels
data = result.data(0)
statevectors = {
    'init': data['init'],
    'after_h': data['after_h'],
    'after_cx': data['after_cx'],
}

