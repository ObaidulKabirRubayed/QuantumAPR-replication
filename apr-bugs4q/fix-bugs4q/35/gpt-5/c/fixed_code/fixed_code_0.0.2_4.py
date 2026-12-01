import qiskit as qk
from qiskit.ignis.mitigation import *
qreg = qk.QuantumRegister(7)
layout = {qreg[0]: 12, 
          qreg[1]: 11,
          qreg[2]: 13, 
          qreg[3]: 17, 
          qreg[4]: 14, 
          qreg[5]: 15, 
          qreg[6]: 6}


########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal') 
print(meas_calibs[0])

# The following line now works with a valid, one-to-one initial_layout
qk.compiler.transpile(meas_calibs, initial_layout=layout)

