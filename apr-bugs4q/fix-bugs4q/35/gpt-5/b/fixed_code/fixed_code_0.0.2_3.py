import qiskit as qk
from qiskit.ignis.mitigation import *

qreg = qk.QuantumRegister(7)

# Use a valid, injective initial layout only for the qubits actually used
# in the calibration circuits (0, 1, 2). Avoid duplicate physical indices.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile with the valid initial layout
qk.compiler.transpile(meas_calibs, initial_layout=layout)

