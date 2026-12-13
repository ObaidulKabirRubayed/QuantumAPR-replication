import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Create a quantum register with 7 qubits
qreg = qk.QuantumRegister(7)

# Define a **valid** initial layout.
# Each logical qubit must map to a *unique* physical qubit.
# Only the qubits that appear in the calibration circuits (0, 1, 2) need to be mapped.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13,
    # The remaining logical qubits can be omitted or mapped to other free physical qubits
}

# Generate measurement‑calibration circuits for qubits 0, 1, and 2
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal')
print(meas_calibs[0])

# Transpile the calibration circuits using the layout.
# `qk.transpile` (alias of `qk.compiler.transpile`) works with a list of circuits.
transpiled_calibs = qk.transpile(meas_calibs, initial_layout=layout)

