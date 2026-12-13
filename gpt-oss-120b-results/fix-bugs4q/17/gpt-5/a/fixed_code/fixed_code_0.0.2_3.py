from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)

# Use explicit qubit and classical bit objects to ensure the permutation is respected
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], backend=QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

