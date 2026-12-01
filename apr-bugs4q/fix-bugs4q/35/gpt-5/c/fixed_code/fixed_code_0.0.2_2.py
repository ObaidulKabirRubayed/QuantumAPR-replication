import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Use a valid initial layout: each virtual qubit maps to a unique physical qubit.
# Only map the qubits actually used in the calibration (0, 1, 2).
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

########## error mitigation ##########

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Transpile with the valid initial layout
qk.compiler.transpile(meas_calibs, initial_layout=layout)

