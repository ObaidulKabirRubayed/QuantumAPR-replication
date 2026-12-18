from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)

# Apply the permutation measurement manually to ensure correct mapping
permutation = [(1, 1), (0, 0), (2, 2)]  # (qubit_index, classical_bit_index)
for q_idx, c_idx in permutation:
    qc.measure(q[q_idx], c[c_idx])

BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

