import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal
from qiskit.transpiler import Layout

# Define a single QuantumRegister that will be reused by the calibration circuits
qreg = qk.QuantumRegister(7, 'q')

# Use a one-to-one initial layout (no duplicate physical qubits)
# Note: qreg[5] was mapped to 12 before (duplicate of qreg[0]); changed to 15.
layout = Layout({
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,
    qreg[6]: 6
})

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)
print(meas_calibs[0])

# Transpile the calibration circuits with the initial layout (specify it only once)
transpiled_meas_calibs = qk.transpile(meas_calibs, initial_layout=layout)

