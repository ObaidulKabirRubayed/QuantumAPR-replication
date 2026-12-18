from qiskit import QuantumCircuit
import inspect

def _call_gate(gate_func, *args, **kwargs):
    """
    Call a QuantumCircuit gate method, silently ignoring any keyword arguments
    that the method does not accept.

    Parameters
    ----------
    gate_func : callable
        The gate method to be invoked (e.g., qc.cx, qc.ccx, ...).
    *args : tuple
        Positional arguments for the gate.
    **kwargs : dict
        Keyword arguments (e.g., label, ctrl_state). Only those present in the
        gate's signature are forwarded.
    """
    sig = inspect.signature(gate_func)
    # Keep only kwargs that the gate actually supports
    allowed_kwargs = {k: v for k, v in kwargs.items() if k in sig.parameters}
    gate_func(*args, **allowed_kwargs)

# Build the circuit
qc = QuantumCircuit(3)

# Use the helper to pass label and ctrl_state even if the underlying
# gate does not support them.
_call_gate(qc.cx, 0, 1, label='Label', ctrl_state=0)
_call_gate(qc.ccx, 0, 1, 2, label='Label', ctrl_state=1)

