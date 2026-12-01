from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister, execute
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)

# Map qubits to classical bits with a permutation so that q0 -> c1
qc.measure([1, 0, 2], [0, 1, 2])

res = execute([qc], AerSimulator(), shots=1).result()
print("counts = " + str(res.get_counts()))

