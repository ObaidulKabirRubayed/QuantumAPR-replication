import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Define a quantum register that will be used for the calibration circuits
qreg = qk.QuantumRegister(7)

# Provide a valid initial layout: each logical qubit maps to a *unique* physical qubit.
# (In the original code qreg[0] and qreg[5] were both mapped to physical qubit 12,
# which creates a conflict and leads to the DAG‑cycle error during transpilation.)
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to 15 to avoid duplicate mapping
    qreg[6]: 6,
}

# Generate measurement‑calibration circuits for the three logical qubits 0,1,2.
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])   # display one of the raw calibration circuits

# Transpile each calibration circuit individually using the valid layout.
# Passing a list of circuits together with an initial layout caused the
# 'not a DAG' error because the layout conflicted with the circuit's qubits.
transpiled_calibs = [qk.transpile(circ, initial_layout=layout) for circ in meas_calibs]

print(transpiled_calibs[0])   # display the transpiled version

