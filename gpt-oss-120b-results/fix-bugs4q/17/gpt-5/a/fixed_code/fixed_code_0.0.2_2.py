from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, execute
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n, name="q")
c = ClassicalRegister(n, name="c")
qc = QuantumCircuit(q, c, name="circuit")

# Flip the first qubit
qc.x(0)

# Measure qubits in a permuted order: map qubit 0 → classical bit 1,
# qubit 1 → classical bit 0, qubit 2 → classical bit 2.
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# Run the circuit on the state‑vector method of the QasmSimulator
backend_opts_sv = {"method": "statevector"}
result_sv = execute([qc], backend=QasmSimulator(),
                    backend_options=backend_opts_sv,
                    shots=1).result()

print("counts = " + str(result_sv.get_counts()))

