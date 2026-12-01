from qiskit import *
from qiskit.providers.aer import *
n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
# Map q1->c0, q0->c1, q2->c2 so the X on q0 appears in c1, yielding '010'
qc.measure([1, 0, 2], [0, 1, 2])
BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

