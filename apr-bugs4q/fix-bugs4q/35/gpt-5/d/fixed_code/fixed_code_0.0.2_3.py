import qiskit as qk
from qiskit.ignis.mitigation.measurement import complete_meas_cal
from qiskit import Aer

# Build the register that will be used by the calibration circuits
qreg = qk.QuantumRegister(7, 'qr')

# Provide a valid, injective initial layout.
# Map ONLY the qubits used by the calibration circuits and avoid duplicates.
# If you want to use device qubit indices (e.g., 11, 12, 13), make sure to
# transpile against a backend that has at least that many qubits.
layout = {
    qreg[0]: 12,
    qreg[1]: 11,
    qreg[2]: 13
}

########## error mitigation ##########
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2], qr=qreg, circlabel='mcal'
)

# Choose a backend so the physical qubit indices in 'initial_layout' are meaningful
backend = Aer.get_backend('qasm_simulator')  # Replace with a real backend if desired

# Transpile with the specified backend and initial layout
transpiled = qk.compiler.transpile(meas_calibs, backend=backend, initial_layout=layout)

print(transpiled[0])

