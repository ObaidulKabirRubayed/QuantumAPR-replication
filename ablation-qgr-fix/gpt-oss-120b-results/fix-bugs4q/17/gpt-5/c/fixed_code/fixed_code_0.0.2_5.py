from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)

# Measure qubits in the order that maps qubit 0 to classical bit 1.
# This ensures the resulting bit‑string reflects the intended permutation.
qc.measure([0, 1, 2], [1, 0, 2])

BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

