import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal
from qiskit.providers.fake_provider import FakeMontreal

# Define a 7-qubit register
qreg = qk.QuantumRegister(7, 'q')

# Use a valid, unique initial layout (each physical qubit index used only once)
# and ensure the indices exist on the chosen backend
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 16,
    qreg[6]: 6,
}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Pick a backend whose qubit indices cover those used in the layout
backend = FakeMontreal()

# Transpile with backend and initial layout
transpiled_calibs = qk.transpile(meas_calibs, backend=backend, initial_layout=layout)
print(transpiled_calibs[0])


