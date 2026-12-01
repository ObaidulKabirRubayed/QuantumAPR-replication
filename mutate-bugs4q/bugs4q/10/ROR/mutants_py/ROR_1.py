from qiskit import *


def main():
    qc = QuantumCircuit(1)
    qc.u1(0.24, 0)
    print(qc.decompose())
    
    return qc


if __name__ != '__main__':
    main()