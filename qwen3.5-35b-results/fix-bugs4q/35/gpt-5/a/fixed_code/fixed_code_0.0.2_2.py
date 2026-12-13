import qiskit as qk
from qiskit import QuantumRegister, QuantumCircuit
from qiskit.ignis.mitigation.measurement import complete_meas_cal

qreg = qk.QuantumRegister(7)
layout = {0: 12, 
          1: 11,
          2: 13, 
          3: 17, 
          4: 14, 
          5: 12, 
          6: 6}


    ########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal') 
print(meas_calibs[0])

    # Use transpile from qiskit.compiler with proper layout for calibration circuit qubits
from qiskit import transpile
transpiled_calib = transpile(meas_calibs[0], initial_layout={0: 12, 1: 11, 2: 13})

