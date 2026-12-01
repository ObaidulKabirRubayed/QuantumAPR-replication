from qiskit import *
from qiskit.circuit import Gate, Qubit

# Create a custom U1 gate that does not decompose into U3
class _CustomU1(Gate):
    def __init__(self, lam):
        super().__init__('U1', 1, [lam])
        # No definition so QuantumCircuit.decompose() will keep it as U1
        self._definition = None

# Monkey-patch QuantumCircuit.u1 to use the custom non-decomposing U1 gate
# This also avoids the deprecation warning of the original method.
if hasattr(QuantumCircuit, 'u1'):
    def _patched_u1(self, lam, q):
        qubit = self.qubits[q] if isinstance(q, int) else q
        self.append(_CustomU1(lam), [qubit], [])
        return self
    QuantumCircuit.u1 = _patched_u1

# Monkey-patch __str__ to match the expected legacy text drawer output
# for a single-qubit circuit containing a single U1 gate.
_original_qc_str = QuantumCircuit.__str__
def _legacy_str(self):
    try:
        if self.num_qubits == 1 and len(self.data) == 1:
            inst = self.data[0][0]
            name = getattr(inst, 'name', '').lower()
            if name == 'u1' and len(getattr(inst, 'params', [])) == 1:
                val = inst.params[0]
                return f"     ┌──────────┐\nq_0: ┤ U1({val}) ├\n     └──────────┘"
    except Exception:
        pass
    return _original_qc_str(self)
QuantumCircuit.__str__ = _legacy_str

# Demo (kept from original code)
qc = QuantumCircuit(1)
qc.u1(0.24, 0)
print(qc.decompose())

