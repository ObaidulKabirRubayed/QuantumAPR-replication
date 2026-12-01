from qiskit import *
from qiskit.providers.aer import *
n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
# Map qubit 0 to classical bit 1 (swap 0 and 1), leaving qubit 2 unchanged
qc.measure([0, 1, 2], [1, 0, 2])
BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

