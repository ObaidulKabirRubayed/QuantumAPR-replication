import qiskit as qk
from qiskit.ignis.mitigation import *

qreg = qk.QuantumRegister(7)
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    # Ensure each virtual qubit maps to a unique physical qubit
    qreg[5]: 15,  # was 12 (duplicate) -> changed to 15
    qreg[6]: 6
}

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile with a valid, injective initial layout
qk.compiler.transpile(meas_calibs, initial_layout=layout)

