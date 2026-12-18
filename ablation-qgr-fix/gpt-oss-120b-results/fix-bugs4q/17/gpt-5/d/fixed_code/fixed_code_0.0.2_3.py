from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Number of qubits / classical bits
n = 3

# Create registers
q = QuantumRegister(n, name="q")
c = ClassicalRegister(n, name="c")

# Build the circuit
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)                                   # Flip qubit 0 to |1>
# Permute only the classical bits: qubit 0 → c[1], qubit 1 → c[0], qubit 2 → c[2]
qc.measure([0, 1, 2], [1, 0, 2])

# Run on the QASM simulator (state‑vector method is unnecessary for counts)
backend = Aer.get_backend("qasm_simulator")
result = execute(qc, backend=backend, shots=1).result()
print("counts = " + str(result.get_counts()))

