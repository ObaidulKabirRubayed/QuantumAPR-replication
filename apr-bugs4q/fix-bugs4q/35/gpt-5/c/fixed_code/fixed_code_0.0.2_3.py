import qiskit as qk
from qiskit.ignis.mitigation import *

# Create a 7-qubit register
qreg = qk.QuantumRegister(7)

# Map only the qubits actually used in the calibration circuits,
# and ensure each virtual qubit maps to a unique physical qubit.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

########## error mitigation ##########

# Build measurement calibration circuits for qubits 0, 1, 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile using a valid initial layout (no duplicate physical indices)
qk.compiler.transpile(meas_calibs, initial_layout=layout)

