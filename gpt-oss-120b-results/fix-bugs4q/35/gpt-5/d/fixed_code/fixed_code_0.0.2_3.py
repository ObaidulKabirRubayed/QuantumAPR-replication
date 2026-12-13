import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Define a quantum register with named qubits
qreg = qk.QuantumRegister(7, "q")

# Physical layout for the qubits we will use.
# Each virtual qubit must map to a *unique* physical qubit.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to avoid duplicate mapping
    qreg[6]: 6,
}

# Create the calibration circuits for measurement error mitigation
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel="mcal",
)

# Transpile each calibration circuit separately with the desired initial layout
transpiled_calibs = [
    qk.transpile(circ, initial_layout=layout) for circ in meas_calibs
]

# Example: show the first transpiled calibration circuit
print(transpiled_calibs[0])

