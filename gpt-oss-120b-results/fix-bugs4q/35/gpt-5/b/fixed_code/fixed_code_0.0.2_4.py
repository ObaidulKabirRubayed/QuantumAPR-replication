import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# ----------------------------------------------------------------------
# Define a quantum register.  The name of the register is optional but
# makes the circuit drawings clearer.
# ----------------------------------------------------------------------
qreg = qk.QuantumRegister(7, "q")

# ----------------------------------------------------------------------
# A *valid* initial layout is required when the circuits are transpiled.
# Each virtual qubit must be mapped to a **unique** physical qubit.
# Only the qubits that appear in the calibration circuits (0, 1, 2)
# need to be included in the layout.
# ----------------------------------------------------------------------
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
}

# ----------------------------------------------------------------------
# Generate the measurement‑calibration circuits for the three qubits.
# ----------------------------------------------------------------------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel="mcal"
)

print(meas_calibs[0])

# ----------------------------------------------------------------------
# Transpile the calibration circuits using the (now correct) layout.
# ----------------------------------------------------------------------
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

print(transpiled_calibs[0])

