import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Choose a backend when using an initial_layout that refers to physical qubits
backend = qk.Aer.get_backend('qasm_simulator')

# Build the register only for the qubits you will calibrate
qreg = qk.QuantumRegister(3, 'q')

# Use a valid one-to-one initial layout for ONLY the qubits used by the circuits
# (avoid duplicates and unmapped/unused qubits in the layout)
layout = {
    qreg[0]: 0,
    qreg[1]: 1,
    qreg[2]: 2
}

# ---------- error mitigation ----------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)
print(meas_calibs[0])

# Transpile with the backend and the valid initial layout
meas_calibs = qk.compiler.transpile(meas_calibs, backend=backend, initial_layout=layout)

