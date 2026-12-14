from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n, 'q')
c = ClassicalRegister(n, 'c')
qc = QuantumCircuit(q, c, name="circuit")

qc.x(q[0])
qc.measure(q[1], c[1])
qc.measure(q[0], c[0])
qc.measure(q[2], c[2])

BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

