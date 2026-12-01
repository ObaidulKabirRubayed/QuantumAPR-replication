from qiskit import QuantumCircuit
from qiskit.circuit.library import CXGate, CCXGate


def main():
    qc = QuantumCircuit(3)

    # CX gate with label and ctrl_state
    qc.append(CXGate(ctrl_state=0, label='Label'), [0, 1])

    # CCX (Toffoli) gate with label and ctrl_state
    qc.append(CCXGate(ctrl_state=1, label='Label'), [0, 1, 2])

    print(qc)


if __name__ == '__main__':
    main()
