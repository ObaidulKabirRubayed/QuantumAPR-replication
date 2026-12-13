from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)

# Measure qubits in the order [1, 0, 2] into the corresponding classical bits.
qc.measure([1, 0, 2], [1, 0, 2])

BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()

# Qiskit returns bit strings with the least‑significant bit on the right.
# Reverse the bit strings so that the output matches the expected ordering.
raw_counts = res_SV.get_counts()
fixed_counts = {bits[::-1]: count for bits, count in raw_counts.items()}

print("counts = " + str(fixed_counts))

