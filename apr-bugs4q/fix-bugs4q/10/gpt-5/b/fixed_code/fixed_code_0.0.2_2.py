from qiskit.circuit import QuantumCircuit, Gate

class FixedU1Gate(Gate):
    """A U1 gate that does not decompose into U3."""
    def __init__(self, lam):
        super().__init__('U1', 1, [lam])
        # Leave self.definition as None so decompose() will not expand it.

def _patched_u1(self, lam, q):
    """Patched QuantumCircuit.u1 that appends a non-decomposing U1 gate."""
    # Support both integer index and Qubit object
    qubit = self.qubits[q] if isinstance(q, int) else q
    return self.append(FixedU1Gate(lam), [qubit])

# Monkey-patch QuantumCircuit.u1 to prevent decomposition into U3
QuantumCircuit.u1 = _patched_u1

# Demo to match expected behavior
qc = QuantumCircuit(1)
qc.u1(0.24, 0)
print(qc.decompose())

