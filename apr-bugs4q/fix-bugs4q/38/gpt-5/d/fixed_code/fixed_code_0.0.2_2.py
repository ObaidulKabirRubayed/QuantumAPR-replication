from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build circuit
qc = QuantumCircuit(2)
qc.save_statevector(label='initial')      # Save initial state
qc.h(0)
qc.save_statevector(label='after_h')      # Save state after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='after_cx')     # Save state after CNOT (final state)

# Run on a statevector simulator (no shots needed for statevector)
sim = AerSimulator(method='statevector')
result = sim.run(qc).result()

# Retrieve all saved statevectors by label
data = result.data(0)
statevectors = {
    'initial': data['initial'],
    'after_h': data['after_h'],
    'after_cx': data['after_cx']
}

