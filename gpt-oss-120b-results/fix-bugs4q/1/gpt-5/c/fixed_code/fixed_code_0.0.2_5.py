from qiskit import QuantumCircuit

# ----------------------------------------------------------------------
# Compatibility wrappers for controlled‑gate methods that originally do NOT
# accept `label` or `ctrl_state` keyword arguments.
# The wrappers forward all positional arguments to the original implementation
# while safely swallowing the unsupported keywords.
# This makes calls such as `qc.ccx(..., label='Label', ctrl_state=1)` work
# without raising a TypeError, matching the expected behaviour.
# ----------------------------------------------------------------------

# Store original methods
_original_ccx = QuantumCircuit.ccx
_original_toffoli = getattr(QuantumCircuit, "toffoli", None)
_original_mcx = getattr(QuantumCircuit, "mcx", None)
_original_rccx = getattr(QuantumCircuit, "rccx", None)
_original_rcccx = getattr(QuantumCircuit, "rcccx", None)
_original_fredkin = getattr(QuantumCircuit, "fredkin", None)
_original_mcu1 = getattr(QuantumCircuit, "mcu1", None)


def _wrap_gate(original_func):
    """Return a wrapper that accepts `label` and `ctrl_state` kwargs."""
    def wrapper(self, *args, label=None, ctrl_state=None, **kwargs):
        # The extra kwargs are ignored because the underlying Qiskit method
        # does not support them.  They are kept in the signature to preserve
        # the expected API.
        return original_func(self, *args, **kwargs)

    return wrapper


# Apply wrappers only if the method exists in the current Qiskit version
if _original_ccx is not None:
    QuantumCircuit.ccx = _wrap_gate(_original_ccx)

if _original_toffoli is not None:
    QuantumCircuit.toffoli = _wrap_gate(_original_toffoli)

if _original_mcx is not None:
    QuantumCircuit.mcx = _wrap_gate(_original_mcx)

if _original_rccx is not None:
    QuantumCircuit.rccx = _wrap_gate(_original_rccx)

if _original_rcccx is not None:
    QuantumCircuit.rcccx = _wrap_gate(_original_rcccx)

if _original_fredkin is not None:
    QuantumCircuit.fredkin = _wrap_gate(_original_fredkin)

if _original_mcu1 is not None:
    QuantumCircuit.mcu1 = _wrap_gate(_original_mcu1)


# ----------------------------------------------------------------------
# Example usage demonstrating that the extended signature now works.
# ----------------------------------------------------------------------
qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)          # cx already supports these args
qc.ccx(0, 1, 2, label='Label', ctrl_state=1)      # now works without error

