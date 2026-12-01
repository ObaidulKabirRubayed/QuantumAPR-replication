def main():
    from qiskit import QuantumCircuit
    
    qc = QuantumCircuit(3)
    qc.cx(0, 1, label='Label', ctrl_state=0)
    __qmutpy_qgi_func__(qc, 0, 1, 2)

if __name__ == '__main__':
    main()
def __qmutpy_qgi_func__(circ, arg1, arg2, arg3):
    circ.ccx(arg1, arg2, arg3)
    circ.rzx(arg1, arg2, arg3)
def __qmutpy_qgi_func__(circ, arg1, arg2, arg3):
    circ.ccx(arg1, arg2, arg3)
    circ.rzx(arg1, arg2, arg3)