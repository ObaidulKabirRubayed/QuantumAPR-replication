from qiskit import QuantumCircuit

class MyQuantumCircuit(QuantumCircuit):
    """
    Subclass of QuantumCircuit that adds support for ``label`` and ``ctrl_state``
    keyword arguments to gates that don't accept them (e.g. ``ccx``). The extra
    arguments are ignored, allowing existing code that supplies them to run
    without raising TypeError.
    """
    def ccx(self, control_qubit1, control_qubit2, target_qubit,
            label=None, ctrl_state=None, **kwargs):
        # ``label`` and ``ctrl_state`` are not part of the original ``ccx`` API.
        # We simply forward the required positional arguments to the parent method,
        # discarding the extra keywords.
        return super().ccx(control_qubit1, control_qubit2, target_qubit, **kwargs)


# Use the subclassed circuit so that calls with ``label`` and ``ctrl_state`` work.
qc = MyQuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)
qc.ccx(0, 1, 2, label='Label', ctrl_state=1)

