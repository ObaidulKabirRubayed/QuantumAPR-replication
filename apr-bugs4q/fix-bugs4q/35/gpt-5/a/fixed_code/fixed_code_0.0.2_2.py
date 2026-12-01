import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Create a quantum register large enough for your application
qreg = qk.QuantumRegister(7, 'q')

########## error mitigation ##########
# Only map the qubits used in the calibration circuits, and ensure the mapping is unique.
# (Duplicate physical indices in initial_layout are invalid.)
layout = {
    qreg[0]: 0,
    qreg[1]: 1,
    qreg[2]: 2
}

meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile the calibration circuits with a valid initial layout
qk.compiler.transpile(meas_calibs, initial_layout=layout)

