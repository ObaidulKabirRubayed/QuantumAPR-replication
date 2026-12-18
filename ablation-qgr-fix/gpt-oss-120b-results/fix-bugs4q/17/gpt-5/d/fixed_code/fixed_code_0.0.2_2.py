from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

n = 3
q = QuantumRegister(n, name="q")
c = ClassicalRegister(n, name="c")
qc = QuantumCircuit(q, c, name="circuit")

# Apply X gate to qubit 0
qc.x(0)

# Measure with a specific permutation:
#   qubit 0 -> classical bit 1
#   qubit 1 -> classical bit 0
#   qubit 2 -> classical bit 2
qc.measure(q[0], c[1])
qc.measure(q[1], c[0])
qc.measure(q[2], c[2])

# Run on the statevector‑based QasmSimulator
backend_opts = {"method": "statevector"}
result = execute([qc], Aer.get_backend("qasm_simulator"),
                 backend_options=backend_opts, shots=1).result()
print("counts = " + str(result.get_counts()))

