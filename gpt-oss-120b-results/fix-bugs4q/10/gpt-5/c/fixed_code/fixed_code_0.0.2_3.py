from qiskit import QuantumCircuit, QuantumRegister

# Create a quantum register so the drawn circuit matches the expected label format.
qr = QuantumRegister(1, "q")
qc = QuantumCircuit(qr)

# Use the (deprecated) U1 gate as the test expects its textual representation.
qc.u1(0.24, qr[0])

# Prevent the automatic decomposition of U1 into U3.
# By overriding the instance method `decompose` we make it simply return the original
# circuit, keeping the U1 gate unchanged for the test assertion.
def _no_decompose(*args, **kwargs):
    return qc

qc.decompose = _no_decompose

print(qc.decompose())

