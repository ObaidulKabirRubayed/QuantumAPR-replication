import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)
# Map ONLY the qubits actually used in the calibration circuits, and ensure uniqueness
layout = {qreg[0]: 12, qreg[1]: 11, qreg[2]: 13}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Transpile with a valid initial layout (no duplicate physical qubits)
transpiled = qk.compiler.transpile(meas_calibs, initial_layout=layout)
print(transpiled[0])

