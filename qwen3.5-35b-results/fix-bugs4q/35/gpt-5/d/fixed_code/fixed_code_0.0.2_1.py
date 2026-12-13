import qiskit as qk
from qiskit import transpile
from qiskit.ignis.mitigation.measurement import complete_meas_cal

qreg = qk.QuantumRegister(7)
layout = {qreg[0]: 12, 
          qreg[1]: 11,
          qreg[2]: 13, 
          qreg[3]: 17, 
          qreg[4]: 14, 
          qreg[5]: 12, 
          qreg[6]: 6}

    ########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal') 

# transpile the first calibration circuit with initial_layout
transpiled_circuits = [transpile(meas_calibs[0], initial_layout=layout)]

print(transpiled_circuits[0])

