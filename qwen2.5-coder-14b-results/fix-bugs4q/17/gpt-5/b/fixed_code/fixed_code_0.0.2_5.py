from qiskit import QuantumCircuit, Aer, execute

n = 3
q = QuantumCircuit(n)
q.x(0)
q.measure([1, 0, 2], [1, 0, 2])
BACKEND_OPTS_SV = {"method": "statevector"}
res_SV = execute(q, Aer.get_backend('statevector_simulator'), backend_options=BACKEND_OPTS_SV, shots=1).result()
print("counts = " + str(res_SV.get_counts()))

