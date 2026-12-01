from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

def main():
    qc = QuantumCircuit(3)
    # cx already supports label and ctrl_state
    qc.cx(0, 1, label='Label', ctrl_state=0)

    # ccx does not accept label/ctrl_state as kwargs on QuantumCircuit methods in some versions.
    # Build an equivalent controlled-X gate with the desired label and ctrl_state and append it.
    ccx_gate = XGate(label='Label').control(2, ctrl_state=1)
    qc.append(ccx_gate, [0, 1, 2])
    return qc

