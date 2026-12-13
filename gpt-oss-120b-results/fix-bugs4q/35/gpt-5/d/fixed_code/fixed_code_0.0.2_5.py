import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# ------------------------------------------------------------------
# Define a quantum register with 7 qubits (virtual qubits)
# ------------------------------------------------------------------
qreg = qk.QuantumRegister(7)

# Map the virtual qubits to physical qubits on the backend.
# NOTE: each virtual qubit must be mapped to a *unique* physical qubit.
# The original code mapped qreg[0] and qreg[5] to the same physical qubit (12),
# which is illegal and leads to errors during transpilation.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    qreg[3]: 17,
    qreg[4]: 14,
    qreg[5]: 15,   # changed from 12 to a free physical qubit
    qreg[6]: 6,
}

# ------------------------------------------------------------------
# Create the measurement‑calibration circuits
# ------------------------------------------------------------------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],   # the *virtual* qubits we want to calibrate
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])   # sanity‑check: display one of the calibration circuits

# ------------------------------------------------------------------
# Transpile the calibration circuits with the explicit layout.
# Use the top‑level `transpile` function (the old
# `qk.compiler.transpile` is deprecated and expects a single circuit,
# not a list, which caused the “not a DAG” error).
# ------------------------------------------------------------------
transpiled_calibs = qk.transpile(
    meas_calibs,               # a list of QuantumCircuit objects
    initial_layout=layout      # enforce the virtual‑to‑physical mapping
)

# If you need to execute the circuits later, you can use the transpiled list:
# qk.execute(transpiled_calibs, backend=backend, shots=8192)

