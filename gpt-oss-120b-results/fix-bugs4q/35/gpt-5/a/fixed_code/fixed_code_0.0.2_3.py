import qiskit as qk
# The measurement‑calibration utilities live in qiskit.ignis.mitigation.measurement
# (they are also available via qiskit_experiments, but the old import still works.)
from qiskit.ignis.mitigation.measurement import complete_meas_cal

# ----------------------------------------------------------------------
# 1. Define a register that contains **only** the qubits we will calibrate.
#    Using a 7‑qubit register together with a layout that maps several
#    logical qubits to the same physical qubit leads to an invalid layout.
# ----------------------------------------------------------------------
qreg = qk.QuantumRegister(3, "q")          # logical qubits 0,1,2

# 2. Create a valid initial layout – every logical qubit must map to a
#    *different* physical qubit.  The layout keys have to be the actual
#    Qubit objects from *qreg*.
layout = {
    qreg[0]: 12,   # logical qubit 0 → physical qubit 12
    qreg[1]: 11,   # logical qubit 1 → physical qubit 11
    qreg[2]: 13,   # logical qubit 2 → physical qubit 13
}

# ----------------------------------------------------------------------
# 3. Generate the measurement‑calibration circuits for the three qubits.
# ----------------------------------------------------------------------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qreg,
    circlabel="mcal",
)

# ----------------------------------------------------------------------
# 4. Transpile the calibration circuits using the specified layout.
#    `qk.transpile` (or `qk.compiler.transpile`) accepts a list of
#    circuits, returning a list of transpiled circuits.
# ----------------------------------------------------------------------
meas_calibs = qk.transpile(meas_calibs, initial_layout=layout)

# Example: show the first transpiled calibration circuit
print(meas_calibs[0])

