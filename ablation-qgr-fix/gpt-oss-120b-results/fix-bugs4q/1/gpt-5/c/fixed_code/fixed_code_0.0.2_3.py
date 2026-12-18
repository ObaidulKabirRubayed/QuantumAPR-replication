import inspect
from qiskit import QuantumCircuit

def _call_with_supported_kwargs(method, *args, **kwargs):
    """
    Call a QuantumCircuit method with only the keyword arguments it supports.

    Parameters
    ----------
    method : callable
        The QuantumCircuit method to be called.
    *args : Any
        Positional arguments for the method.
    **kwargs : Any
        Keyword arguments that may include ``label`` or ``ctrl_state``.

    Returns
    -------
    Any
        Whatever the original method returns.
    """
    # Determine which keyword arguments the method actually accepts
    try:
        signature = inspect.signature(method)
        supported_kwargs = {
            name: value
            for name, value in kwargs.items()
            if name in signature.parameters
        }
    except (ValueError, TypeError):
        # If we cannot get a signature (unlikely for Qiskit methods), fall back to no kwargs
        supported_kwargs = {}

    return method(*args, **supported_kwargs)


qc = QuantumCircuit(3)

# The ``cx`` gate supports ``label`` and ``ctrl_state`` in recent Qiskit versions,
# so we can pass them directly.
qc.cx(0, 1, label='Label', ctrl_state=0)

# ``ccx`` (Toffoli) does **not** accept ``label`` or ``ctrl_state``.
# Use the helper to filter out unsupported keywords.
_call_with_supported_kwargs(qc.ccx, 0, 1, 2, label='Label', ctrl_state=1)

