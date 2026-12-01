import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

qreg = qk.QuantumRegister(7)

# Map each virtual qubit to a UNIQUE physical qubit index
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,  # fixed: was 12 (duplicate), now unique
    qreg[6]: 6
}

# Choose a backend (use a real device backend for hardware runs)
backend = qk.Aer.get_backend('qasm_simulator')

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile with the provided initial layout and backend
meas_calibs = qk.transpile(meas_calibs, backend=backend, initial_layout=layout)

