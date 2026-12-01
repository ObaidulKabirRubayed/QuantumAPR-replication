import qiskit as qk
from qiskit.ignis.mitigation import *

def main():
    qreg = qk.QuantumRegister(7)
    layout = {qreg[0]: 12, \
        qreg[1]: 11, \
        qreg[2]: 13, \
        qreg[3]: 17, \
        qreg[4]: 14, \
        qreg[5]: 12, \
        qreg[6]: 6}
    
    
    
    
    (meas_calibs, state_labels) = complete_meas_cal(
        qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
    print(meas_calibs[0])
    
    
    qk.compiler.transpile(meas_calibs, initial_layout=layout)

if not (__name__ == '__main__'):
    main()