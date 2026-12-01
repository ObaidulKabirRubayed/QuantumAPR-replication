import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Create a 7-qubit register
qreg = qk.QuantumRegister(7)

# Provide a valid (one-to-one) initial layout only for the qubits used in the
# measurement calibration circuits. Avoid mapping multiple virtual qubits to the
# same physical qubit.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile with the valid initial layout
qk.compiler.transpile(meas_calibs, initial_layout=layout, optimization_level=0)

