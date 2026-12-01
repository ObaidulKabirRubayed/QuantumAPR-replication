def main():
    from qiskit import QuantumCircuit
    
    qc = QuantumCircuit(3)
    qc.cx(0, 1, label='Label', ctrl_state=0)
    __qmutpy_qmi_func__(qc, 0)

if __name__ == '__main__':
    main()
def __qmutpy_qmi_func__(circ, qubit):
    circ.x(qubit)
    measur_cr = ClassicalRegister(circ.num_qubits)
    circ.add_register(measur_cr)
    circ.measure(qubit, measur_cr)