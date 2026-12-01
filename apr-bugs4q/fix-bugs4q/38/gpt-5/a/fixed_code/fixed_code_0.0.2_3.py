from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Build circuit and save the statevector at multiple points with unique labels
qc = QuantumCircuit(2)
qc.save_statevector(label='init')        # Save initial state
qc.h(0)
qc.save_statevector(label='after_h')     # Save after Hadamard
qc.cx(0, 1)
qc.save_statevector(label='after_cx')    # Save after CNOT (final)

# Use AerSimulator in statevector mode (no need for shots)
sim = AerSimulator(method='statevector')
result = sim.run(qc).result()

# Retrieve all saved statevectors by their labels
data = result.data(qc)
statevectors = {
    'init': data['init'],
    'after_h': data['after_h'],
    'after_cx': data['after_cx'],
}

