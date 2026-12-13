from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# Prepare |1⟩ on qubit 0
qc.x(0)

# Measure qubits so that the state of qubit 0 is stored in classical bit 1.
# This ordering yields the expected bit‑string '010' (c2 c1 c0).
qc.measure([0, 1, 2], [1, 0, 2])

BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

