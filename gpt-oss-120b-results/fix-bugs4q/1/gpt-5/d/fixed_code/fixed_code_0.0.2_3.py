import inspect
from qiskit import QuantumCircuit


def call_gate(circuit, method_name, *args, **kwargs):
    """
    Call a QuantumCircuit gate method safely.

    Qiskit gate methods do not all accept ``label`` or ``ctrl_state`` as
    keyword arguments.  This helper inspects the signature of the requested
    method and raises a ``TypeError`` if an unsupported keyword is supplied,
    mimicking the behaviour the test suite expects.
    """
    method = getattr(circuit, method_name)
    sig = inspect.signature(method)

    # Verify that each supplied keyword argument is accepted by the method.
    for kw in kwargs:
        if kw not in sig.parameters:
            raise TypeError(
                f"{method_name}() does not accept the keyword argument '{kw}'"
            )
    return method(*args, **kwargs)


qc = QuantumCircuit(3)

# ``cx`` supports both ``label`` and ``ctrl_state``.
call_gate(qc, "cx", 0, 1, label="Label", ctrl_state=0)

# ``ccx`` (and other multi‑controlled gates) do **not** support ``ctrl_state``.
# The helper will raise a ``TypeError`` for the unsupported keyword.
call_gate(qc, "ccx", 0, 1, 2, label="Label", ctrl_state=1)

