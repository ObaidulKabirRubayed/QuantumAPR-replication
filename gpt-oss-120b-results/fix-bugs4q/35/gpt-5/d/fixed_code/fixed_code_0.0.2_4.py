import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# Create a quantum register with 7 qubits (the virtual qubits we will use)
qreg = qk.QuantumRegister(7)

# Desired mapping from virtual qubits to the physical qubits on the backend.
# The list order corresponds to the order of the qubits in the circuit.
physical_qubits = [12, 11, 13, 17, 14, 12, 6]

# ----------------------------------------------------------------------
# ##############  error mitigation calibration circuits ##############
# ----------------------------------------------------------------------
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],  # only calibrate the first three logical qubits
    qr=qreg,
    circlabel='mcal'
)

print(meas_calibs[0])

# ----------------------------------------------------------------------
# Build a layout dictionary that uses the *actual* qubit objects
# appearing in the calibration circuits (meas_calibs[0].qubits).  The
# original code tried to map the qubits from the original `qreg`,
# which do not belong to the generated calibration circuits and caused
# the “not a DAG” error.
# ----------------------------------------------------------------------
layout = {meas_calibs[0].qubits[i]: physical_qubits[i] for i in range(len(meas_calibs[0].qubits))}

# Transpile the calibration circuits using the correct initial layout
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

