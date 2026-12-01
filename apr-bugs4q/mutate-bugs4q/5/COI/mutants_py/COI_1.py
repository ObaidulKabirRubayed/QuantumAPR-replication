from qiskit import *



def main():
    qasm = 'OPENQASM 2.0;\n    include "qelib1.inc";\n    qreg q[1];\n    creg c[1];\n    measure q -> c;'
    
    
    
    
    qc = QuantumCircuit()
    qc.from_qasm_str(qasm)
    
    print(qc.qasm())
    
    return qc.qasm()


if not (__name__ == '__main__'):
    main()