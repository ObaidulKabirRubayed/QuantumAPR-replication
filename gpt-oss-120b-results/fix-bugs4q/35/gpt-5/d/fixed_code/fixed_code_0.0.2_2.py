import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Define a quantum register with 7 qubits
qreg = qk.QuantumRegister(7)

# Define a **valid** layout: each virtual qubit must map to a *unique* physical qubit.
# The original layout mapped qreg[0] and qreg[5] to the same physical qubit (12),
# which caused the “not a DAG” error. We assign a distinct physical qubit to qreg[5].
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to a free physical qubit
    qreg[6]: 6,
}

########## error mitigation ##########

# Generate measurement calibration circuits for qubits 0, 1, and 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel='mcal'
)
print(meas_calibs[0])

# Transpile the calibration circuits using the (now valid) initial_layout
meas_calibs = qk.transpile(meas_calibs, initial_layout=layout)

# The transpiled circuits can now be executed on a backend, e.g.:
# backend = qk.Aer.get_backend('qasm_simulator')
# job = qk.execute(meas_calibs, backend=backend, shots=8192)

