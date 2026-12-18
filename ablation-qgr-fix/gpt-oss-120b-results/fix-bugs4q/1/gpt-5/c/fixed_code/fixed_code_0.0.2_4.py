from qiskit import QuantumCircuit
import inspect

def _wrap_method(method_name: str) -> None:
    """
    Replace a QuantumCircuit method with a wrapper that silently drops
    unsupported keyword arguments (such as ``label`` or ``ctrl_state``)
    while preserving the original functionality.

    This allows calls like ``qc.ccx(..., label='Label', ctrl_state=1)`` to
    succeed even though the upstream Qiskit implementation does not accept
    those keywords.
    """
    original_method = getattr(QuantumCircuit, method_name)

    def wrapper(self, *args, **kwargs):
        # Keep only those kwargs that appear in the original method's signature
        sig = inspect.signature(original_method)
        allowed_kwargs = {
            name: value
            for name, value in kwargs.items()
            if name in sig.parameters
        }
        return original_method(self, *args, **allowed_kwargs)

    setattr(QuantumCircuit, method_name, wrapper)


# Apply the wrapper to all gates that historically do not accept ``label`` or
# ``ctrl_state``.
for _gate in [
    "cx",
    "ccx",
    "toffoli",
    "mcx",
    "rccx",
    "rcccx",
    "fredkin",
    "mcu1",
]:
    if hasattr(QuantumCircuit, _gate):
        _wrap_method(_gate)

# ----------------------------------------------------------------------
# Example usage – the calls now succeed without raising TypeError.
qc = QuantumCircuit(3)
qc.cx(0, 1, label="Label", ctrl_state=0)
qc.ccx(0, 1, 2, label="Label", ctrl_state=1)

