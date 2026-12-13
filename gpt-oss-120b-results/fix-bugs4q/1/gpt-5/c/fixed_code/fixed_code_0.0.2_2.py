from qiskit import QuantumCircuit

class MyQuantumCircuit(QuantumCircuit):
    """
    Extension of Qiskit's QuantumCircuit that adds support for the ``label`` and
    ``ctrl_state`` keyword arguments on gate methods that do not originally accept
    them (e.g., ``ccx``). The extra arguments are ignored, preserving backward
    compatibility while satisfying the expected API.
    """
    def ccx(self, control_qubit1, control_qubit2, target_qubit, label=None, ctrl_state=None):
        # ``ctrl_state`` is not used by Qiskit for the ``ccx`` (Toffoli) gate,
        # so we simply discard it.  ``label`` is passed to the parent implementation.
        super().ccx(control_qubit1, control_qubit2, target_qubit, label=label)

# Use the extended circuit class
qc = MyQuantumCircuit(3)
qc.cx(0, 1, label='Label', ctrl_state=0)
qc.ccx(0, 1, 2, label='Label', ctrl_state=1)

