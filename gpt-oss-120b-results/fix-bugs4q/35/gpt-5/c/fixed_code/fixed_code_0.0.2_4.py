import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Create a quantum register with 7 qubits
qreg = qk.QuantumRegister(7, "q")

# Map each *virtual* qubit to a distinct *physical* qubit.
# The original code mapped qreg[0] and qreg[5] to the same physical qubit (12),
# which creates an invalid layout and leads to the "not a DAG" error.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,  # <-- changed to a free physical qubit
    qreg[6]: 6,
}

# Generate measurement‑calibration circuits for qubits 0, 1, and 2.
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel="mcal"
)

# Transpile the calibration circuits using the explicit, valid layout.
# Using a layout with unique physical qubits prevents the DAG cycle error.
transpiled_calibs = qk.transpile(meas_calibs, initial_layout=layout)

print(transpiled_calibs[0])

