import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Quantum register used by the calibration circuits
qreg = qk.QuantumRegister(7, 'q')

# Use a one-to-one initial layout and only map the qubits you actually calibrate/use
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

# Transpile with a backend; pass initial_layout only here (not again in execute)
backend = qk.Aer.get_backend('qasm_simulator')
transpiled_meas_calibs = qk.transpile(meas_calibs, backend=backend, initial_layout=layout)

