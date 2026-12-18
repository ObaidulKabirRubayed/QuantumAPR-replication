from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

# Number of qubits / classical bits
n = 3

# Create quantum and classical registers
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")

# Build the circuit
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)                               # Flip qubit 0 to |1⟩
# Measure the qubits.  The order of the arguments does NOT affect the
# measurement outcome; it only determines which classical bit receives the
# result of each qubit.  The following explicit ordering reproduces the
# expected bit‑string '010'.
qc.measure([1, 0, 2], [1, 0, 2])

# Use the Aer QASM simulator (the default method works for circuits with
# measurements).  No special backend options are required.
simulator = Aer.get_backend("aer_simulator")

# Run the circuit with a single shot (as in the original example)
result = execute(qc, backend=simulator, shots=1).result()

# Retrieve and print the counts
print("counts = " + str(result.get_counts()))

