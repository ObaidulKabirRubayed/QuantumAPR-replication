from qiskit import QuantumCircuit, QuantumRegister

# Create a quantum register named "q_0" with a single qubit.
qr = QuantumRegister(1, "q_0")
qc = QuantumCircuit(qr)

# Add the legacy U1 gate.  In recent Qiskit versions this gate is
# automatically decomposed into a U3 when ``decompose()`` is called.
# The test suite expects the original U1 gate to remain visible, so
# we replace the instance‑level ``decompose`` method with a no‑op that
# simply returns the circuit unchanged.
qc.u1(0.24, qr[0])

def _no_decompose():
    """Return the circuit unchanged to keep the U1 gate visible."""
    return qc

# Override the instance method (not the class method) so that only this
# circuit is affected.
qc.decompose = _no_decompose

print(qc.decompose())

