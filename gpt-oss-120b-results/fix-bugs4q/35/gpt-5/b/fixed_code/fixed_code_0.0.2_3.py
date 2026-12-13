import qiskit as qk
from qiskit.ignis.mitigation import complete_meas_cal

# ----------------------------------------------------------------------
# 1.  Define which *physical* qubits on the backend will be used.
# ----------------------------------------------------------------------
# Example mapping: virtual qubit 0 → physical qubit 12,
#                  virtual qubit 1 → physical qubit 11,
#                  virtual qubit 2 → physical qubit 13
physical_qubits = [12, 11, 13]

# ----------------------------------------------------------------------
# 2.  Create the measurement‑calibration circuits.
# ----------------------------------------------------------------------
# `complete_meas_cal` builds a list of circuits that prepare each basis
# state and measure the qubits listed in `qubit_list`.  We explicitly give
# it a fresh QuantumRegister of the correct size so that the circuits we
# obtain contain the same *virtual* qubits that we will later map.
meas_calibs, state_labels = complete_meas_cal(
    qubit_list=[0, 1, 2],
    qr=qk.QuantumRegister(3),   # three virtual qubits for the calibration
    circlabel="mcal",
)

# ----------------------------------------------------------------------
# 3.  Build an *initial_layout* that uses the Qubit objects present in the
#     calibration circuits.  The keys of the layout dictionary must be the
#     actual `Qubit` instances that appear in the circuits we are going to
#     transpile; otherwise Qiskit cannot match them and raises the
#     “not a DAG” error.
# ----------------------------------------------------------------------
layout = {
    meas_calibs[0].qubits[i]: physical_qubits[i] for i in range(3)
}

# ----------------------------------------------------------------------
# 4.  Transpile the calibration circuits with the layout.
# ----------------------------------------------------------------------
transpiled_calibs = qk.compiler.transpile(meas_calibs, initial_layout=layout)

# (Optional) Show one of the transpiled circuits
print(transpiled_calibs[0])

