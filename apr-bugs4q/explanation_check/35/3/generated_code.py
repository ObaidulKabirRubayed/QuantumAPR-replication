import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Use a register that matches the number of qubits you want to calibrate
qr = qk.QuantumRegister(3, 'q')

########## error mitigation ##########
# Build measurement calibration circuits on the 3-qubit register
meas_calibs, state_labels = complete_meas_cal(qubit_list=[0, 1, 2], qr=qr, circlabel='mcal')
print(meas_calibs[0])

# Provide a one-to-one initial layout only for the qubits used in the circuits
# (ensure there are no duplicate physical qubits in the mapping)
layout = {qr[0]: 12, qr[1]: 11, qr[2]: 13}

# Transpile with the valid initial layout (pass a backend here if desired)
transpiled = qk.compiler.transpile(meas_calibs, initial_layout=layout)
print(transpiled[0])

