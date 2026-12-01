from qiskit import *
from qiskit.extensions import HGate, CXGate
import qiskit.quantum_info as qi

def main():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    
    qc.draw('mpl')
    
    
    qi.Operator.from_label('HI')
    
    
    qi.Operator.from_label('CX')

if not (__name__ == '__main__'):
    main()