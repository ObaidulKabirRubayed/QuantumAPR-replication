from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n, name="q")
c = ClassicalRegister(n, name="c")
qc = QuantumCircuit(q, c, name="circuit")

# Apply an X gate to qubit 0
qc.x(0)

# Map qubit 0 → classical bit 1, qubit 1 → classical bit 0, qubit 2 → classical bit 2
qc.measure([0, 1, 2], [1, 0, 2])

# Use the statevector method for the QasmSimulator
backend_opts = {"method": "statevector"}
result = execute(
    qc,
    backend=QasmSimulator(),
    backend_options=backend_opts,
    shots=1,
).result()

print("counts = " + str(result.get_counts()))

