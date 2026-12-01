from qiskit import QuantumCircuit
from qiskit.circuit.library import XGate


def main():
    qc = QuantumCircuit(3)

    # CX with label and ctrl_state
    cx_gate = XGate().control(num_ctrl_qubits=1, ctrl_state=0, label="Label")
    qc.append(cx_gate, [0, 1])

    # CCX with label and ctrl_state
    ccx_gate = XGate().control(num_ctrl_qubits=2, ctrl_state=1, label="Label")
    qc.append(ccx_gate, [0, 1, 2])

    print(qc.draw())


if __name__ == "__main__":
    main()
