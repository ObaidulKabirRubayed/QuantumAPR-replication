import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# Create a quantum register that will be used for the measurement calibration circuits
qreg = qk.QuantumRegister(7, name="q")

# Define a **valid** layout that maps each logical qubit used in the calibration
# circuits to a **distinct** physical qubit on the backend.
# (Only the qubits that actually appear in the calibration circuits need to be mapped.)
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    # The remaining entries are omitted because they are not needed for the
    # calibration of qubits 0, 1 and 2 and having duplicate physical indices
    # would raise an error.
}

########## error mitigation ##########

# Generate the measurement‑calibration circuits for qubits 0, 1 and 2.
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel="mcal"
)

print(meas_calibs[0])

# Transpile the calibration circuits with the user‑defined initial layout.
# The result is a list of transpiled circuits that can be executed on the backend.
transpiled_calibs = qk.transpile(meas_calibs, initial_layout=layout)

# (Optionally) you can now run the transpiled circuits on a backend, e.g.:
# backend = qk.IBMQ.get_provider(hub='ibm-q').get_backend('ibmq_quito')
# job = qk.execute(transpiled_calibs, backend=backend, shots=8192)

