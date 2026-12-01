import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Create a 7-qubit register (only 0,1,2 are used for the calibration circuits below)
qreg = qk.QuantumRegister(7, 'q')

# Provide a valid, one-to-one initial layout ONLY for the qubits being calibrated.
# Do not map different virtual qubits to the same physical qubit.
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

# Apply the initial_layout once during transpilation (do not also pass it to execute)
transpiled_calibs = qk.transpile(meas_calibs, initial_layout=layout)

