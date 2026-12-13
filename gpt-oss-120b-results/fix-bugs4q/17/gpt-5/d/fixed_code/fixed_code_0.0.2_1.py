from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer

# Number of qubits / classical bits
n = 3

# Quantum and classical registers
q = QuantumRegister(n, name="q")
c = ClassicalRegister(n, name="c")

# Create the circuit
qc = QuantumCircuit(q, c, name="circuit")

# Flip the first qubit to |1>
qc.x(0)

# Explicitly map each qubit to the desired classical bit.
# This avoids the ambiguous behaviour of `measure([q], [c])` with a permutation.
qc.measure(q[0], c[1])  # qubit 0 → classical bit 1
qc.measure(q[1], c[0])  # qubit 1 → classical bit 0
qc.measure(q[2], c[2])  # qubit 2 → classical bit 2

# Use the AerSimulator with the statevector method (as in the original code)
sim = Aer.get_backend("aer_simulator")
sim.set_options(method="statevector")

# Run the circuit
result = sim.run(qc, shots=1).result()
print("counts = " + str(result.get_counts()))

