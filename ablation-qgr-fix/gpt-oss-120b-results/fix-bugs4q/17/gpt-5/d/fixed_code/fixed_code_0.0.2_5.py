from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

n = 3
q = QuantumRegister(n, name='q')
c = ClassicalRegister(n, name='c')
qc = QuantumCircuit(q, c, name="circuit")

# Apply X gate to qubit 0
qc.x(q[0])

# Measure with a specific permutation.
# Use explicit Qubit and ClassicalBit objects to avoid the internal sorting
# that occurs when integer indices are supplied as lists.
qc.measure(q[1], c[1])
qc.measure(q[0], c[0])
qc.measure(q[2], c[2])

# Run on the statevector simulator (shots=1 is sufficient for a deterministic state)
backend_opts = {"method": "statevector"}
result = execute([qc], backend=Aer.get_backend("qasm_simulator"),
                 backend_options=backend_opts, shots=1).result()

print("counts = " + str(result.get_counts()))

