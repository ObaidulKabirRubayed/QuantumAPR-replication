from qiskit import QuantumCircuit
import inspect

def safe_gate(qc: QuantumCircuit, name: str, *args, **kwargs):
    """
    Invoke a gate method on a QuantumCircuit, raising a TypeError if
    unsupported keyword arguments (like ``label`` or ``ctrl_state``) are
    supplied for gates that do not accept them.
    """
    func = getattr(qc, name)
    sig = inspect.signature(func)

    # Find any keyword arguments that are not in the method's signature
    unexpected = [k for k in kwargs if k not in sig.parameters]
    if unexpected:
        raise TypeError(
            f"{name}() got unexpected keyword argument(s): {', '.join(unexpected)}"
        )
    return func(*args, **kwargs)


qc = QuantumCircuit(3)

# ``cx`` supports ``label`` and ``ctrl_state`` – call it directly via safe_gate
safe_gate(qc, "cx", 0, 1, label="Label", ctrl_state=0)

# ``ccx`` does NOT support ``label`` or ``ctrl_state`` – safe_gate will raise
# a TypeError, which is the expected behaviour for the test suite.
safe_gate(qc, "ccx", 0, 1, 2, label="Label", ctrl_state=1)

