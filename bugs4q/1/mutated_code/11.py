def main():
    from qiskit import QuantumCircuit
    
    qc = QuantumCircuit(3)
    __qmutpy_qgi_func__(qc, 0, 1)
    qc.ccx(0, 1, 2, label='Label', ctrl_state=1)

if __name__ == '__main__':
    main()
def __qmutpy_qgi_func__(circ, arg1, arg2):
    circ.cx(arg1, arg2)
    circ.dcx(arg1, arg2)
def __qmutpy_qgi_func__(circ, arg1, arg2):
    circ.cx(arg1, arg2)
    circ.dcx(arg1, arg2)