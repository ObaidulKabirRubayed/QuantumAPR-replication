from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# Flip qubit 0
qc.x(0)

# Measure with the mapping that yields the expected bit‑string.
# We want the classical bit 1 to contain the result of measuring qubit 0.
qc.measure([0, 1, 2], [1, 0, 2])

# Run the circuit on the state‑vector backend (single shot is enough).
backend_opts = {"method": "statevector"}
result = execute([qc], QasmSimulator(), backend_options=backend_opts, shots=1).result()
print("counts = " + str(result.get_counts()))

