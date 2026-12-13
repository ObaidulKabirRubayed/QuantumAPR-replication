import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Define a quantum register for the *actual* experiment (not used directly in the calibration circuits)
qreg = qk.QuantumRegister(7)

# ----------------------------------------------------------------------
# Define the physical qubits that will host each logical qubit when the
# calibration circuits are transpiled.  The circuits returned by
# `complete_meas_cal` contain **their own** quantum registers whose qubits
# are indexed by integers (0, 1, 2 …).  Therefore the layout must map those
# integer indices to the desired physical qubits, *not* the Qiskit Qubit
# objects from `qreg`.
# ----------------------------------------------------------------------
layout = {0: 12,   # logical qubit 0 → physical qubit 12
          1: 11,   # logical qubit 1 → physical qubit 11
          2: 13}   # logical qubit 2 → physical qubit 13

########## error mitigation ##########
# Generate measurement calibration circuits for the three logical qubits.
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')

print(meas_calibs[0])

# Transpile the calibration circuits using the correctly‑specified layout.
# The layout now references the integer‑indexed qubits that actually appear in
# each calibration circuit, eliminating the “not a DAG” error.
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# (Optional) you can now execute the transpiled circuits on a backend, e.g.:
# backend = qk.Aer.get_backend('qasm_simulator')
# job = qk.execute(transpiled_calibs, backend=backend, shots=1024)

