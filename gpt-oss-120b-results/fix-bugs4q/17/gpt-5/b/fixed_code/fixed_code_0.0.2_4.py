from qiskit import *
from qiskit.providers.aer import AerSimulator

# Number of qubits / classical bits
n = 3

# Quantum and classical registers
q = QuantumRegister(n)
c = ClassicalRegister(n)

# Build the circuit
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)                                   # Flip qubit 0 to state |1⟩

# Measure with an explicit permutation:
#   qubit 0 → classical bit 1
#   qubit 1 → classical bit 0
#   qubit 2 → classical bit 2
qc.measure([0, 1, 2], [1, 0, 2])

# Use the AerSimulator with the statevector method
backend = AerSimulator(method="statevector")
result = backend.run(qc, shots=1).result()

# Show the counts
print("counts = " + str(result.get_counts()))

