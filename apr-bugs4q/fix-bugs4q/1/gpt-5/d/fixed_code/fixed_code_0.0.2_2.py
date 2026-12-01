from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate

def main():
    qc = QuantumCircuit(3)
    # CX already supports label/ctrl_state in QuantumCircuit
    qc.cx(0, 1, label='Label', ctrl_state=0)

    # QuantumCircuit.ccx does not accept label/ctrl_state.
    # Build a 2-controlled X gate explicitly so we can pass these parameters.
    toffoli = XGate().control(2, ctrl_state=1, label='Label')
    qc.append(toffoli, [0, 1, 2])

    return qc

