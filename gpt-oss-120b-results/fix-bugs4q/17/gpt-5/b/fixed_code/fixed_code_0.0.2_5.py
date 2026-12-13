from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)

# Measure qubit 0 into classical bit 1, qubit 1 into classical bit 0,
# and qubit 2 into classical bit 2. This ordering yields the expected
# bitstring '010' for the prepared state.
qc.measure([0, 1, 2], [1, 0, 2])

BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

