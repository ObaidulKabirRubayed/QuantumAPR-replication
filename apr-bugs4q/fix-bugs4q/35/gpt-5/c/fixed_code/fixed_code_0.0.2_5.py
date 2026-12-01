import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Map only the qubits used in the calibration circuits and ensure a one-to-one mapping
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

# ---------- error mitigation ----------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile with a valid initial_layout (no duplicate physical qubits)
qk.compiler.transpile(meas_calibs, initial_layout=layout)

