from qiskit import *
from qiskit.visualization import *

def main():
    
    qc = QuantumCircuit(2)
    
    
    qc.initialize(0, 0)
    qc.initialize(0, 0)
    
    
    
    
    
    
    qc.h(0)
    qc.h(1)
    
    
    
    qc.cx(0, 1)
    
    
    qc.h(0)
    qc.h(1)
    
    
    usim = Aer.get_backend('unitary_simulator')
    qobj = assemble(qc)
    unitary = usim.run(qobj).result().get_unitary()
    array_to_latex(unitary, pretext='\\text{Circuit = }\n')

if not (__name__ == '__main__'):
    main()