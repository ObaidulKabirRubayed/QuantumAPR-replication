from qiskit import *
from qiskit.providers.aer import *
n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
# Measure qubits to classical bits in an order that yields the expected bitstring.
# Mapping: qubit 0 → classical bit 1, qubit 1 → classical bit 0, qubit 2 → classical bit 2
qc.measure([0, 1, 2], [1, 0, 2])
BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute([qc], QasmSimulator(), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

