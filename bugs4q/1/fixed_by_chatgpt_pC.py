def main():
    from qiskit import QuantumCircuit

    qc = QuantumCircuit(3)
    # cx gate supports ctrl_state as an integer
    qc.cx(0, 1, ctrl_state=0)
    # ccx gate does not take label or ctrl_state
    qc.ccx(0, 1, 2)


if __name__ == '__main__':
    main()
