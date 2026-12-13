from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# Apply X gate to qubit 0
qc.x(0)

# Measure qubits in the order [1, 0, 2] into classical bits [1, 0, 2]
qc.measure([1, 0, 2], [1, 0, 2])

# Use the newer AerSimulator backend (QasmSimulator is deprecated)
backend = AerSimulator(method="statevector")
result = execute([qc], backend=backend, shots=1).result()

# Qiskit returns counts in little‑endian order (c[2]c[1]c[0]).
# Reverse the bit strings so that the order matches the measurement list
raw_counts = result.get_counts()
reordered_counts = {bits[::-1]: count for bits, count in raw_counts.items()}

print("counts = " + str(reordered_counts))

