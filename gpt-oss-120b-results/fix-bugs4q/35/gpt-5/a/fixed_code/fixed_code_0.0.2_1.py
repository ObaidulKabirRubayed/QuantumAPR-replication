import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# ----------------------------------------------------------------------
# Define a logical‑to‑physical qubit mapping that will be used for the
# calibration circuits.  The mapping is expressed in terms of the *index*
# of the logical qubit (0, 1, 2) because each calibration circuit contains a
# fresh QuantumRegister.
# ----------------------------------------------------------------------
physical_mapping = {0: 12, 1: 11, 2: 13}

# ----------------------------------------------------------------------
# Build the measurement‑error‑mitigation calibration circuits.
# ----------------------------------------------------------------------
# Use a fresh QuantumRegister that has exactly the qubits we calibrate.
# (Using the same register object for all circuits would create new
# Qubit objects each time, which would make a layout that refers to the
# original register invalid and raise the “not a DAG” error.)
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qk.QuantumRegister(3),
    circlabel='mcal',
)

print(meas_calibs[0])

# ----------------------------------------------------------------------
# Transpile each calibration circuit with the correct layout.
# ----------------------------------------------------------------------
transpiled_calibs = []
for circ in meas_calibs:
    # Build a layout that maps the *actual* qubits of this circuit to the
    # desired physical qubits.
    layout = {circ.qubits[i]: physical_mapping[i] for i in range(3)}
    transpiled_circ = qk.transpile(circ, initial_layout=layout)
    transpiled_calibs.append(transpiled_circ)

# `transpiled_calibs` is now ready to be executed on the backend.

