from qiskit import *
from qiskit.visualization import *
from math import pi

def main():
    backend = Aer.get_backend('qasm_simulator')
    
    qr = QuantumRegister(4, name='qr')
    
    cr = ClassicalRegister(4, name='cr')
    
    
    qc = QuantumCircuit(qr, cr, name='solve_linear_sys')
    
    
    n0 = 0
    n1 = 0
    
    for i in range(10):
        
        qc.x(qr[2])
        
        
        qc.h(qr[0])
        qc.h(qr[1])
        qc.u1(pi, qr[0])
        qc.u1(pi / 2, qr[1])
        qc.cx(qr[1], qr[2])
        
        
        qc.h(qr[0])
        qc.cu1((-pi) / 2, qr[0], qr[1])
        qc.h(qr[1])
        
        
        qc.x(qr[1])
        qc.cu3(pi / 16, 0, 0, qr[0], qr[3])
        qc.cu3(pi / 8, 0, 0, qr[1], qr[3])
        
        
        qc.x(qr[1])
        qc.h(qr[1])
        qc.cu1(pi / 2, qr[0], qr[1])
        qc.h(qr[0])
        
        qc.cx(qr[1], qr[2])
        qc.u1((-pi) / 2, qr[1])
        qc.u1(-pi, qr[0])
        
        qc.h(qr[1])
        qc.h(qr[0])
        
        
        qc.measure(qr[0], cr[0])
        qc.measure(qr[1], cr[1])
        qc.measure(qr[2], cr[2])
        qc.measure(qr[3], cr[3])
        
        job = execute(qc, backend=backend, shots=8192)
        result = job.result()
        
        
        n0 = n0 + result.get_data('solve_linear_sys')['counts']['1000']
        n1 = n1 + result.get_data('solve_linear_sys')['counts']['1100']
        
        
        print(result)
        
        plot_histogram(result.get_counts())
        
        
        
        qc.reset(qr)
        
        
        p = n0 / n1
        print(n0)
        print(n1)
        print(p)

if not (__name__ == '__main__'):
    main()