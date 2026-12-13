from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

# Apply an X gate to qubit 0
qc.x(0)

# Measure with the desired permutation: qubit 1 → c[1], qubit 0 → c[0], qubit 2 → c[2]
qc.measure(1, 1)
qc.measure(0, 0)
qc.measure(2, 2)

# Run the circuit on the Qasm simulator using the statevector method
backend = Aer.get_backend("qasm_simulator")
backend_options = {"method": "statevector"}
result = execute(qc, backend, backend_options=backend_options, shots=1).result()
print("counts = " + str(result.get_counts()))

