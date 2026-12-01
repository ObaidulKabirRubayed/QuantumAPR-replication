from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile

# Prefer the modern AerSimulator (respects measure permutations correctly)
try:
    from qiskit_aer import AerSimulator
except ImportError:
    # Fallback for environments exposing Aer via qiskit.providers.aer
    from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)
# Measure with a permutation: qubits [1, 0, 2] -> classical bits [1, 0, 2]
qc.measure([1, 0, 2], [1, 0, 2])

# Use AerSimulator with statevector method; transpile before run
backend = AerSimulator(method="statevector")
tqc = transpile(qc, backend)
res = backend.run(tqc, shots=1).result()

print("counts = " + str(res.get_counts(tqc)))

