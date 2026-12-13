from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, Aer, execute

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

# Apply an X gate to qubit 0
qc.x(0)

# Measure each qubit into the designated classical bit explicitly.
# This guarantees that the permutation [1, 0, 2] is respected.
qc.measure(1, 1)
qc.measure(0, 0)
qc.measure(2, 2)

# Run the circuit on the statevector method of the Aer Qasm simulator.
backend = Aer.get_backend("aer_simulator")
backend_options = {"method": "statevector"}
result = execute([qc], backend, backend_options=backend_options, shots=1).result()

print("counts = " + str(result.get_counts()))

