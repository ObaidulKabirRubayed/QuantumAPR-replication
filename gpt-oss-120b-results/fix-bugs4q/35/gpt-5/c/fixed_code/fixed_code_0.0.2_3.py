import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Define a quantum register that will be used for the calibration circuits.
qreg = qk.QuantumRegister(7, "q")

# Initial layout must map **virtual qubit indices** (integers) to physical qubit
# indices on the backend. Using the QuantumRegister objects as keys creates an
# invalid mapping that leads to a ``'not a DAG'`` error when the circuits are
# transpiled.
layout = {
    0: 12,
    1: 11,
    2: 13,
    3: 17,
    4: 14,
    5: 12,
    6: 6,
}

# Generate the measurement‑calibration circuits.
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Transpile the calibration circuits with the correct initial layout.
# ``qk.transpile`` can accept a list of circuits; the layout dict now uses the
# proper integer keys, so the transpiler no longer raises the DAGCircuitError.
transpiled_calibs = qk.transpile(meas_calibs, initial_layout=layout)

