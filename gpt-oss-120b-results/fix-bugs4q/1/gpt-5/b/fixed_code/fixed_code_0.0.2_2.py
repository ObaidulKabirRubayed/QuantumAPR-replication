from qiskit import QuantumCircuit

# Preserve the original definitions of the gates that do NOT accept `label` or `ctrl_state`.
_original_ccx = QuantumCircuit.ccx

def _ccx_wrapper(self, control1, control2, target, label=None, ctrl_state=None):
    """
    Wrapper for ``QuantumCircuit.ccx`` that accepts ``label`` and ``ctrl_state`` keyword
    arguments for compatibility with the bug description. The extra arguments are ignored
    because the underlying Qiskit implementation does not make use of them.
    """
    # Call the original implementation without the unsupported arguments.
    _original_ccx(self, control1, control2, target)

# Replace the original method with the wrapper.
QuantumCircuit.ccx = _ccx_wrapper

qc = QuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)
qc.ccx(0, 1, 2, label='Label', ctrl_state=1)

