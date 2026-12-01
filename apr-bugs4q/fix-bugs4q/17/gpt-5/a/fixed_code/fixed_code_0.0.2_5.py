from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# Prepare |001> (qubit 0 = 1)
qc.x(0)

# Permute measurement so that q0 -> c1, q1 -> c0, q2 -> c2
qc.measure([0, 1, 2], [1, 0, 2])

# Use default simulation method (avoid statevector permutation issue)
res = execute(qc, QasmSimulator(), shots=1).result()
print("counts = " + str(res.get_counts()))

